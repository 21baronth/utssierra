"""Add deterministic Sierra discoveries to the stock tunnel approach."""
import struct

from CookedEdits import CORE, ENGINE, Graph, NULL, SELF, boolean, byte, integer, scalar, vector
from PakKit import branch_false, field, jump, op, pack, peek, raw, unpack
from VehicleEdits import SIERRA99_PATH, SOFT_CLASS_FUNCTIONS, VEHICLE_PATH, export_bytes, linear_color, load_class, replace_export, set_hero_local


TUNNEL = "UnderTheSandREDUX/Content/_OBJECTS/ChangeBiom/BP_ChangeBiom"
STATE = "/Game/_HERO/PS_HeroState"
VERSION = "0.8.18"


def assemble(start, nodes, labels):
    """Resolve Blueprint jump targets in VM coordinates."""
    address = start
    for node in nodes:
        if isinstance(node, str):
            if node in labels:
                raise ValueError(f"Duplicate branch label {node}")
            labels[node] = address
        elif isinstance(node, tuple):
            _, condition = node
            address += 5 + (condition.vm if condition is not None else 0)
        else:
            address += node.vm
    result = raw(b"")
    for node in nodes:
        if isinstance(node, tuple):
            target, condition = node
            result += jump(labels[target]) if condition is None else branch_false(labels[target], condition)
        elif not isinstance(node, str):
            result += node
    return result


def patch_tunnel(bp):
    asset = "BP_ChangeBiom"
    name = "ExecuteUbergraph_" + asset
    _, _, start = bp.export_entry(name)
    graph = Graph(bp, asset, start+1844)
    if unpack("ii", bp.exports, graph.script-8) != (966,1358):
        raise ValueError("Unexpected stock tunnel script")
    imports = [
        ("Package", CORE, STATE, None),
        ("BlueprintGeneratedClass", ENGINE, "PS_HeroState_C", STATE),
        ("Class", CORE, "KismetArrayLibrary", ENGINE),
        ("KismetArrayLibrary", ENGINE, "Default__KismetArrayLibrary", ENGINE),
        ("ScriptStruct", CORE, "Transform", ENGINE),
        ("ScriptStruct", CORE, "Vector", CORE),
        ("ScriptStruct", CORE, "LinearColor", CORE),
        ("ScriptStruct", CORE, "HitResult", ENGINE),
    ]
    functions = [
        ("EqualEqual_IntInt", "KismetMathLibrary"), ("IsValid", "KismetSystemLibrary"),
        ("Array_Contains", "KismetArrayLibrary"), ("Add_VectorVector", "KismetMathLibrary"),
        ("MakeTransform", "KismetMathLibrary"),
        ("Subtract_FloatFloat", "KismetMathLibrary"),
        ("Less_FloatFloat", "KismetMathLibrary"),
        ("Greater_FloatFloat", "KismetMathLibrary"),
        ("Abs", "KismetMathLibrary"),
        ("Add_FloatFloat", "KismetMathLibrary"),
        ("MakeVector", "KismetMathLibrary"),
        ("Subtract_VectorVector", "KismetMathLibrary"),
        ("VSize2D", "KismetMathLibrary"),
        ("LineTraceSingleByProfile", "KismetSystemLibrary"),
        ("GetPlayerPawn", "GameplayStatics"),
        ("BeginDeferredActorSpawnFromClass", "GameplayStatics"),
        ("FinishSpawningActor", "GameplayStatics"),
        *SOFT_CLASS_FUNCTIONS,
    ]
    graph.imports(imports, functions)
    state, truck, pose = "SierraTunnelState", "SierraTunnelTruck", "SierraTunnelTransform"
    player, hit, ground = "SierraTunnelPlayer", "SierraTunnelHit", "SierraTunnelGround"
    origin, shoulder, position = "SierraTunnelOrigin", "SierraTunnelShoulder", "SierraTunnelPosition"
    surface, ignored = "SierraTunnelSurface", "SierraTunnelIgnoredActors"
    bp.append_names([state, truck, pose, player, hit, ground, origin, shoulder, position, surface, ignored,
                     "WorldLoopNumber", "FoundedCars", "SpawnPropetries", "TeleportVehicle", "SetPhysics",
                     "UnlockTrunkItems", "ImpactPoint", "ImpactNormal", "Z", "Pawn", "ArrayProperty"])
    state_class = bp.ref("PS_HeroState_C")
    state_obj, truck_obj, pose_local, player_obj, hit_local, ground_local = (
        graph.local(name) for name in (state, truck, pose, player, hit, ground)
    )
    origin_local, shoulder_local, position_local, surface_local, ignored_local = (
        graph.local(name) for name in (origin, shoulder, position, surface, ignored)
    )
    library = op(0x20, raw(pack("i",bp.ref("Default__KismetArrayLibrary")),8))
    state_literal = op(0x20, raw(pack("i",state_class),8))
    loop = peek(bp,state_obj,field(bp,"WorldLoopNumber",state_class))
    found = peek(bp,state_obj,field(bp,"FoundedCars",state_class))
    old_entry = 0x20c
    def member(value, kind, name):
        return op(0x42, field(bp, name, bp.ref(kind)), value)

    def add(left, right):
        return graph.call("Add_VectorVector", left, right)

    def actor_location(actor):
        return graph.on(actor, "K2_GetActorLocation")

    def is_valid(actor):
        return graph.call("IsValid", actor)

    impact = member(hit_local, "HitResult", "ImpactPoint")
    normal = member(hit_local, "HitResult", "ImpactNormal")
    normal_z = member(normal, "Vector", "Z")
    floor_z = member(impact, "Vector", "Z")
    origin_z = member(ground_local, "Vector", "Z")
    top_z = member(surface_local, "Vector", "Z")
    truck_z = member(position_local, "Vector", "Z")
    rotation = op(0x22, raw(pack("fff", 0, 90, 0)))
    red = linear_color(bp, (1, 0, 0, 1))
    green = linear_color(bp, (0, 1, 0, 1))
    portal = actor_location(SELF)
    portal_distance = graph.call("VSize2D", graph.call("Subtract_VectorVector", origin_local, portal))

    nodes = [
        graph.store_obj(state, graph.call("GetActorOfClass", SELF, state_literal)),
        ("stock", is_valid(state_obj)),
        graph.store_obj(player, graph.call("GetPlayerPawn", SELF, integer(0))),
        ("stock", is_valid(player_obj)),
        set_hero_local(origin_local, actor_location(player_obj)),
        ("stock", graph.call("Less_FloatFloat", portal_distance, scalar(30000))),
    ]
    # The first and third approaches occur with zero and two completed crossings.
    for crossings, path in ((0,VEHICLE_PATH),(2,SIERRA99_PATH)):
        fresh, find_ground, ready, spawn_at, done = (
            f"{label}{crossings}" for label in ("fresh", "ground", "ready", "spawn", "done")
        )
        choose = load_class(graph, path)
        valid = is_valid(truck_obj)
        selection = graph.call("EqualEqual_IntInt", loop, integer(crossings))
        already_found = graph.on(library, "Array_Contains", found, choose)
        # Only recover vehicles below the playable world. Preserve parked vehicles
        # and the class-based discovery record, even when their actor is unloaded.
        nodes.extend([
            graph.store_obj(truck, graph.call("GetActorOfClass", SELF, choose)),
            (fresh, valid),
            set_hero_local(position_local, actor_location(truck_obj)),
            (done, graph.call("Less_FloatFloat", truck_z, scalar(-2000))),
            (find_ground, None),
            fresh,
            (done, selection),
            (find_ground, already_found),
            (done, None),
            find_ground,
            op(0x31, ignored_local, player_obj, truck_obj, op(0x32)),
        ])
        # Prefer the intended pull-off, then use loaded terrain ahead of the
        # player if the portal-side road has not streamed in or has no shoulder.
        sites = (
            (portal, 760, -5200),
            (portal, -760, -5200),
            (origin_local, 520, 1400),
            (origin_local, -520, 1400),
            (origin_local, 420, 850),
            (origin_local, -420, 850),
            (origin_local, 260, 850),
            (origin_local, -260, 850),
        )
        for index, (anchor, x, y) in enumerate(sites):
            miss = f"miss{crossings}_{index}"
            nodes.append(set_hero_local(shoulder_local, add(anchor, vector(x, y, 0))))
            for dx, dy in ((0, 0), (-102, -233), (-102, 233), (102, -233), (102, 233)):
                start = add(shoulder_local, vector(dx, dy, 650))
                end = add(shoulder_local, vector(dx, dy, -1000))
                trace = graph.call("LineTraceSingleByProfile", SELF, start, end, graph.literal_name("Pawn"),
                                   boolean(False), ignored_local, byte(0), hit_local, boolean(True),
                                   red, green, scalar(0))
                nodes.extend([(miss, trace), (miss, graph.call("Greater_FloatFloat", normal_z, scalar(0.75)))])
                if dx == dy == 0:
                    nodes.extend([set_hero_local(ground_local, impact), set_hero_local(surface_local, impact)])
                else:
                    difference = graph.call("Abs", graph.call("Subtract_FloatFloat", floor_z, origin_z))
                    nodes.append((miss, graph.call("Less_FloatFloat", difference, scalar(75))))
                    nodes.extend([(f"{miss}_{dx}_{dy}", graph.call("Greater_FloatFloat", floor_z, top_z)),
                                  set_hero_local(surface_local, impact), f"{miss}_{dx}_{dy}"])
            raised_z = graph.call("Subtract_FloatFloat", top_z, origin_z)
            lift = graph.call("MakeVector", scalar(0), scalar(0),
                              graph.call("Add_FloatFloat", raised_z, scalar(110)))
            nodes.extend([set_hero_local(ground_local, add(ground_local, lift)), (ready, None), miss])
        nodes.extend([(done, None), ready, (spawn_at, valid),
                      graph.on(truck_obj, "TeleportVehicle", ground_local, rotation),
                      graph.on(truck_obj, "SetPhysics", boolean(True)),
                      graph.on(truck_obj, "UnlockTrunkItems"), ("stock", None), spawn_at])
        transform = graph.call("MakeTransform", ground_local, rotation, vector(1, 1, 1))
        spawn = graph.call("BeginDeferredActorSpawnFromClass", SELF, choose, pose_local, byte(3), NULL)
        finish = graph.call("FinishSpawningActor", truck_obj, pose_local)
        nodes.extend([set_hero_local(pose_local, transform),
                      graph.store_obj(truck, spawn), (done, valid),
                      graph.store_obj(truck, finish), (done, valid),
                      graph.on(truck_obj, "SpawnPropetries"), ("stock", None), done])
    nodes.append(("stock", None))
    graph.program = assemble(graph.end, nodes, {"stock": old_entry})
    wrapper = "BndEvt__BP_ChangeBiom_boxStartFade_K2Node_ComponentBoundEvent_3_ComponentBeginOverlapSignature__DelegateSignature"
    data = export_bytes(bp,wrapper)
    expected = pack("BiBiB",0x46,graph.graph_ref,0x1d,old_entry,0x16)
    if data[540:551] != expected:
        raise ValueError("Unexpected stock tunnel approach entry")
    struct.pack_into("<i",data,546,graph.end)
    replace_export(bp,wrapper,data)
    graph.finish([(state,"PS_HeroState_C","CallFunc_GetActorOfClass_ReturnValue"),
                  (truck,"Actor","CallFunc_GetActorOfClass_ReturnValue"),
                  (player,"Pawn","CallFunc_GetActorOfClass_ReturnValue")], transform_local=pose,
                 component_array=ignored, object_array_type="Actor",
                 struct_locals=((hit, "HitResult", 144, 0x8000000020),
                                *((name, "Vector", 12, 0)
                                  for name in (ground, origin, shoulder, position, surface))))
