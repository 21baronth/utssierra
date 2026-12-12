# Changelog

## v1.0.5

- Updated the manual spawn bindings for both Sierra trucks.

## v1.0.4

- Removed the vehicle spawn-pool override. Sierra supplies no fixed world positions or roadside spawn rules for either truck.
- Kept the existing vehicle class paths, save registration, and player-relative test shortcuts.

## v1.0.3

- Declared Sierra vehicle classes, parking order, handling, and launch torque in the Sierra PAK.
- Kept the standalone gameplay Blueprints as the source for UTTAF's build-time merge.

## v1.0.2

- Removed the fixed home bay assignments for both trucks. A separate parking mod can supply their bays.
- Sierra spawn shortcuts now use their normal player-relative placement near home.

## v1.0.1

- Seated the Sierra '99 fuel cap against the restored bedside and removed the duplicate cap from the body mesh.

## v1.0.0

- Restored the stock tunnel transition after reproducing an Unreal access violation in the previous guaranteed-spawn Blueprint. Both trucks remain in the roadside pool from loop 4. The fixed Tunnel 1 and Tunnel 3 placements are retired.
- Kept the approved SIERRA '98 and restored SIERRA '99 bodies, vehicle IDs, console layout, attachments, and parking logic.
- Updated the Windows installer to build v1.0.0 and back up older Sierra releases and stale Sierra compatibility PAKs.
