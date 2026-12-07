"""Blueprint helpers used by the Sierra tunnel builder."""
import struct

from CookedEdits import scalar
from PakKit import EXPORT_RECORD_SIZE, op, pack, raw, unpack

VEHICLE_PATH = "/Game/_CARS/Bear/CAR_Silv"
SIERRA99_PATH = "/Game/_CARS/Bear/CAR_Sierra99"
SOFT_CLASS_FUNCTIONS = (
    ("MakeSoftClassPath", "KismetSystemLibrary"),
    ("Conv_SoftClassPathToSoftClassRef", "KismetSystemLibrary"),
    ("LoadClassAsset_Blocking", "KismetSystemLibrary"),
)


def export_bytes(package, name):
    _, size, start = package.export_entry(name)
    return package.exports[start:start+size]


def replace_export(package, name, payload):
    record, size, offset = package.export_entry(name)
    growth = len(payload) - size
    package.exports[offset:offset+size] = payload
    struct.pack_into("<q", package.header, record + 28, len(payload))
    for i in range(package.export_count):
        at = package.export_offset + i * EXPORT_RECORD_SIZE + 36
        absolute = unpack("q", package.header, at)[0]
        if absolute > len(package.header) + offset:
            struct.pack_into("<q", package.header, at, absolute + growth)
    struct.pack_into("<q", package.header, 169, unpack("q", package.header, 169)[0] + growth)


def linear_color(package, channels):
    return op(0x2f, raw(pack("i", package.ref("LinearColor")), 8), raw(pack("i", 16)),
              *(scalar(channel) for channel in channels), op(0x30))


def load_class(graph, path):
    # Resolve the class after loading the map to avoid item/hero preload cycles.
    name = path.rsplit("/", 1)[-1]
    object_path = op(0x1f, raw(f"{path}.{name}_C".encode("ascii") + b"\0"))
    soft_path = graph.call("MakeSoftClassPath", object_path)
    soft_class = graph.call("Conv_SoftClassPathToSoftClassRef", soft_path)
    return graph.call("LoadClassAsset_Blocking", soft_class)


def set_hero_local(local, value):
    return op(0x0f, raw(local.disk[1:], local.vm-1), local, value)
