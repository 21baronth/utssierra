"""Edits to name tables, preload dependencies, and cooked Blueprint functions."""
import struct

from PakKit import EXPORT_RECORD_SIZE, context, field, final_call, op, pack, raw, unpack, virtual_call

CORE = "/Script/CoreUObject"
ENGINE = "/Script/Engine"
UMG = "/Script/UMG"


def add_imports(package, imports, graph_name=None):
    """Append verified UE4 import records and, for scripts, preload references."""
    def name_parts(value):
        return value if isinstance(value, tuple) else (value, 0)

    package.append_names(list(dict.fromkeys(
        name_parts(value)[0] for kind, script, name, owner in imports for value in (kind, script, name)
    )))
    header = package.header
    records = bytearray()
    added = []
    refs = []
    exact = {}
    if any(isinstance(name, tuple) for _, _, name, _ in imports):
        offset = unpack("i", header, 69)[0]
        for index, name in enumerate(package.imports):
            outer, _, number = unpack("iii", header, offset+index*28+16)
            exact[(name, number, outer)] = -index-1
    for kind, script, name, owner in imports:
        if isinstance(name, str) and name in package.imports:
            refs.append(package.ref(name))
            continue
        outer = exact[(*owner, 0)] if isinstance(owner, tuple) else package.ref(owner) if owner else 0
        label, number = name_parts(name)
        key = label, number, outer
        if key in exact:
            refs.append(exact[key])
            continue
        records += package.fname(script) + package.fname(kind) + pack("iii", outer, package.names.index(label), number)
        package.imports.append(label)
        ref = -len(package.imports)
        exact[key] = ref
        added.append(ref)
        refs.append(ref)

    deps = bytes()
    if graph_name:
        graph, _, _ = package.export_entry(graph_name)
        count, offset = unpack("ii", header, 185)
        first, size = unpack("ii", header, graph + 84)
        if first < 0 or offset + count * 4 != len(header):
            raise ValueError("Unexpected Blueprint preload layout")
        deps = pack("i" * len(added), *added)
        at = offset + (first + size) * 4
        header[at:at] = deps
        struct.pack_into("<i", header, 185, count + len(added))
        struct.pack_into("<i", header, graph + 88, size + len(added))
        for index in range(package.export_count):
            record = package.export_offset + index * EXPORT_RECORD_SIZE
            first_dep = unpack("i", header, record + 84)[0]
            if record != graph and first_dep >= first + size:
                struct.pack_into("<i", header, record + 84, first_dep + len(added))

    for index in range(package.export_count):
        at = package.export_offset + index * EXPORT_RECORD_SIZE + 36
        struct.pack_into("<q", header, at, unpack("q", header, at)[0] + len(records) + len(deps))
    for at in (61, 73, 165, 189):
        struct.pack_into("<i", header, at, unpack("i", header, at)[0] + len(records))
    struct.pack_into("<q", header, 169, unpack("q", header, 169)[0] + len(records) + len(deps))
    struct.pack_into("<i", header, 65, len(package.imports))
    header[package.export_offset:package.export_offset] = records
    package.export_offset += len(records)
    struct.pack_into("<i", header, 24, len(header))
    return refs


class Graph:
    def __init__(self, package, asset, script):
        self.package = package
        self.name = "ExecuteUbergraph_" + asset
        self.script = script
        self.class_name = asset + "_C"
        class_record, _, _ = package.export_entry(self.class_name)
        graph_record, _, _ = package.export_entry(self.name)
        self.graph_ref = (graph_record - package.export_offset) // EXPORT_RECORD_SIZE + 1
        self.class_ref = (class_record - package.export_offset) // EXPORT_RECORD_SIZE + 1
        self.program = raw(b"")
        self.end = unpack("i", package.exports, script - 8)[0] - 1

    def imports(self, classes, functions):
        return add_imports(self.package, classes + [("Function", CORE, name, owner)
                                                   for name, owner in functions], self.name)

    def local(self, name, number=0):
        return op(0x00, field(self.package, name, self.graph_ref, number))

    def call(self, name, *args):
        return final_call(self.package, 0x68, name, *args)

    def on(self, target, name, *args, result=None):
        function = final_call(self.package, 0x1c, name, *args) if name in self.package.imports else self.virtual(name, *args)
        return context(self.package, target, function, result)

    def virtual(self, name, *args):
        return virtual_call(self.package, name, *args)

    def store_obj(self, name, value, number=0):
        return op(0x5f, self.local(name, number), value)

    def literal_name(self, name):
        return op(0x21, raw(self.package.fname(name), 12))

    def finish(self, extra_locals=(), transform_local=None, component_array=None, *,
               struct_locals=(), object_array_type="ActorComponent"):
        package = self.package
        package.extend_ubergraph(self.name, self.script, self.program)
        if transform_local:
            struct_locals = ((transform_local, "Transform", 48, 2), *struct_locals)
        if extra_locals or struct_locals or component_array:
            self.add_locals(extra_locals, struct_locals, component_array, object_array_type)

    def add_locals(self, locals_, struct_locals, component_array, object_array_type):
        package = self.package
        record, _, start = package.export_entry(self.name)
        # These graph UFunctions begin with the common field header and the
        # IntProperty EntryPoint as the first field. Copy the verified 51-byte
        # FObjectProperty template used for the stock graph's object locals.
        section = package.exports[start:self.script - 8]
        if section[24:40] != package.fname("IntProperty") + package.fname("EntryPoint"):
            raise ValueError("Unexpected spawn graph declaration header")
        new = b""
        if locals_:
            donor = section.find(package.fname("ObjectProperty") + package.fname(locals_[0][2]))
            if donor < 0:
                raise ValueError("Missing spawn graph local template")
            template = bytes(section[donor:donor+51])
            new = b"".join(template[:8] + package.fname(name) + template[16:47] + pack("i", package.ref(typ))
                           for name, typ, _ in locals_)
        for name, kind, size, flags in struct_locals:
            new += package.fname("StructProperty") + package.fname(name)
            new += pack("iiiqH", 1, 1, size, flags, 0) + package.fname("None") + bytes(1)
            new += pack("i", package.ref(kind))
        if component_array:
            name = package.fname(component_array)
            ending = package.fname("None") + bytes(1)
            # Match the stock GetComponentsByTag array and its object inner property.
            new += package.fname("ArrayProperty") + name + pack("iiiqH", 1, 1, 16, 0x8008000000, 0) + ending
            new += package.fname("ObjectProperty") + name + pack("iiiqH", 1, 1, 8, 0x80000, 0) + ending
            new += pack("i", package.ref(object_array_type))
        at = self.script - 8
        package.exports[at:at] = new
        count = len(locals_) + len(struct_locals) + bool(component_array)
        struct.pack_into("<i", package.exports, start + 20, unpack("i", section, 20)[0] + count)
        struct.pack_into("<q", package.header, record + 28, unpack("q", package.header, record + 28)[0] + len(new))
        struct.pack_into("<q", package.header, 169, unpack("q", package.header, 169)[0] + len(new))
        for index in range(package.export_count):
            at = package.export_offset + index * EXPORT_RECORD_SIZE + 36
            offset = unpack("q", package.header, at)[0]
            if offset > len(package.header) + start:
                struct.pack_into("<q", package.header, at, offset + len(new))


def integer(value):
    return op(0x1d, raw(pack("i", value)))


def boolean(value):
    return op(0x27 if value else 0x28)


def byte(value):
    return op(0x24, raw(bytes([value])))


def scalar(value):
    return op(0x1e, raw(pack("f", value)))


def vector(x, y, z):
    return op(0x23, raw(pack("fff", x, y, z)))


SELF = op(0x17)
NULL = op(0x2a)
