# Sierra · v1.1.1

Unofficial community mod by 21baronth for **UNDER the SAND · Update 36 · Steam Windows build 27473603**.

Drive two full-size pickups with swappable panels, working accessories and cargo beds. Update 36 handles the primer prompt, sound and empty-can check.

[**PAK**](https://github.com/21baronth/utssierra/releases/download/v1.1.1/UnderTheSand_SIERRA98_v1.1.1_2_P.pak) · [**Windows installer**](https://github.com/21baronth/utssierra/releases/download/v1.1.1/utssierra_v1.1.1_Installer.zip) · [Mod Hub](https://21baronth.github.io/utsmods/) · [Screenshots and guide](https://21baronth.github.io/utsmods/sierra.html) · [Report a bug](https://21baronth.github.io/utsmods/report.html)

Read [IndieMax’s Modding Policy](https://steamcommunity.com/sharedfiles/filedetails/?id=3857664895) and our [policy notice](MODDING_POLICY.md) before using or distributing mods. A purchased copy of the game is required.

## Installation

**In-game mod list and patch warnings** · Installer 1.2.0 includes the shared menu PAK and an offline repair app in `UnderTheSandREDUX/Content`. If a **PATCH WARNING** appears, choose **Exit & Fix Patches**. The app waits for the game to close, backs up conflicting patches and restores the required ones. Reopen the game after confirmation. With just the [menu PAK](https://21baronth.github.io/utsmods/downloads/UnderTheSand_BaronInstalledMods_40_P.pak), the button opens [Hub repair](https://21baronth.github.io/utsmods/?repair=1#web-install). Choose the game folder and review changes in desktop Chrome or Edge. Keep the original PAK names. Remove the menu PAK and BaronPatchRepair EXE with the last mod. The optional [Spawn Shortcuts PAK](https://21baronth.github.io/utsmods/addons/UnderTheSand_BaronSpawnShortcuts_41_P.pak) adds a guide to the pause menu. Place it in `UnderTheSandREDUX/Content/Paks`.

> **Compatibility warning** · With UTTAF, add the pickup patch. With Wagon, choose exactly one return file on its page. Missing or conflicting patches can affect pickups, returning home or cat interactions.

Close the game and back up %LOCALAPPDATA%/UnderTheSandREDUX/Saved/SaveGames. Use one method.

- **Windows installer 1.2.0** · Extract each ZIP to its own folder outside the game and run Install.cmd. Install the mods you want in any order. Each installer adds required patches and backs up obsolete ones offline. Never copy the entire Patches folder.
- **Manual PAK** · Move earlier versions out of UnderTheSandREDUX/Content/Paks. Copy the main PAK and only the matching files below into that folder. Keep their original filenames. [Select your mods to see every required patch](https://21baronth.github.io/utsmods/#patch-finder).
- **Changing mods** · After changing mods by hand, choose Exit & Fix Patches if a warning appears. Repair.cmd is also available in each ZIP. This updates patches without installing the parent mod. Backups go to UnderTheSandREDUX/Content/ModHubBackups. Check the console for warnings before starting the game.

## Manual compatibility PAKs

- [Sierra + UTTAF PAK](https://github.com/21baronth/utssierra/releases/download/v1.1.1/UnderTheSand_Sierra_v1.1.1_UTTAFbeta15_34_P.pak) · Use with Sierra and UTTAF to keep both pickups compatible with vehicle changes.
- [Wagon return · Sierra PAK](https://github.com/21baronth/utssierra/releases/download/v1.1.1/UnderTheSand_Wagon_Return_Sierra104_27_P.pak) · Use with Wagon and Sierra without UTTAF. The Sierra104 file also fits Sierra 1.1.1.
- [All five · Combined PAK](https://github.com/21baronth/utssierra/releases/download/v1.1.1/UnderTheSand_BaronCombined_v36.1_35_P.pak) · Only for all five current mods. Keep Sierra + UTTAF and Wagon return · UTTAF. Remove both separate Kangaroo patches.

## Combining all five mods

Use UTTAF Beta 15.1, Sierra 1.1.1, Wagon 0.3.11, Kangaroo 0.5.1 and Road Rituals 0.9.2. Current installers handle the full set automatically. Manual installs require exactly three extra files alongside the five main PAKs.

[Sierra + UTTAF PAK](https://github.com/21baronth/utssierra/releases/download/v1.1.1/UnderTheSand_Sierra_v1.1.1_UTTAFbeta15_34_P.pak) · [Wagon return · UTTAF PAK](https://github.com/21baronth/utswagon/releases/download/v0.3.11/UnderTheSand_Wagon_Return_UTTAFBeta14or15_27_P.pak) · [All five · Combined PAK](https://github.com/21baronth/utssierra/releases/download/v1.1.1/UnderTheSand_BaronCombined_v36.1_35_P.pak)

Remove Stock, Sierra104 and both separate Kangaroo patches when using the full set. Other versions or mods that override these files may conflict.

## The trucks

| Vehicle | Bodywork | Discovery |
| --- | --- | --- |
| **Sierra '98** | Angular GMT400-style pickup | Managed by [UTTAF](https://21baronth.github.io/utsmods/tweaks-and-fixes.html) when its Sierra spawn rules are available |
| **Sierra '99** | Restored extended-cab bodywork from the v0.5.22 model | Managed by [UTTAF](https://21baronth.github.io/utsmods/tweaks-and-fixes.html) when its Sierra spawn rules are available |

Each truck has its own vehicle and panel IDs, so both can be owned in the same save. Roadside discovery and any fixed world spawn locations come from [UTTAF](https://21baronth.github.io/utsmods/tweaks-and-fixes.html). The standalone Sierra PAK includes manual test bindings.

## Features

- **Working pickups.** Open the doors, hood, tailgate, fuel cap and cross-bed toolbox. The windshield can be fitted and removed through the game's item interactions.
- **Cab and bed details.** Both cabins have a working cassette radio and six cassette slots. The bed has rails, cargo collision and a toolbox lid with opening and closing sounds.
- **Lights and accessories.** Headlights, rear running lights, brakes, reverse lamps and hazard indicators function in game. Fit compatible accessories to the guard, roof light, spoiler, shovel and exterior holder mounts.
- **Powertrain and towing.** Both trucks use the VRUM550M engine and support the stock trailer coupling. Their steering and suspension are tuned for highway and gravel driving.
- **Save and Return Home.** Both trucks persist in the same save. The Sierra mod registers the trucks for saving. [UTTAF](https://21baronth.github.io/utsmods/tweaks-and-fixes.html) can assign home parking bays when its parking feature is enabled.

### Toolbox clearance

Both trucks check the lid’s path before closing. If cargo sticks out or blocks the swing, the lid stays open. Move the item and interact again. The check runs when you click, so keep the path clear during the animation.

## Testing and rollback

Installer 1.2.0 handles patch selection in all 120 installation orders. Repair was checked with all 32 selections. The five main mods are unchanged. The compiled warnings passed all 4,096 combinations of the five mods and seven patches. In-game checks covered missing, conflicting, duplicate and correctly installed patches. Before this menu update, the five mods and three compatibility patches completed an 18.06 km automated drive with a loaded camper, a tunnel crossing, return home and two reloads. Individual combinations have less gameplay coverage.

To roll back, close the game, move the new files out of Paks and restore the previous mods and matching save together. Avoid loading your only save without its required mods.

## SHA-256 checksums

- `UnderTheSand_SIERRA98_v1.1.1_2_P.pak` · `270092d9a0146e8024cd58b1cdd0ed776719cc7cda7398c1fbe665df2d274368`
- `utssierra_v1.1.1_Installer.zip` · `2edb7cc43348ab85a6affa4b940bd36a0987f363329c68544c4e43f5980a9efb`
- `UnderTheSand_Sierra_v1.1.1_UTTAFbeta15_34_P.pak` · `b059f56fe335be61362e02a0c375a6058f286cdcbd3efbdb982f9317ea7f3b86`
- `UnderTheSand_Wagon_Return_Sierra104_27_P.pak` · `d74a0d079355c3556b4fca00beb1ba93ab8179615938512456ab328b6fa26d00`
- `UnderTheSand_BaronCombined_v36.1_35_P.pak` · `54f835fab410074c3ef94a1732c20602977e775be56d788b42dd425c7da35ee8`

## Credits

Original 3D model · [Chevy Silverado 1500 1998 Offroader](https://sketchfab.com/3d-models/chevy-silverado-1500-1998-offroader-a860d3dda964454f8fc3c692bfd8cf08) by [David_Holiday](https://sketchfab.com/David_Holiday) on Sketchfab. Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Baron adapted the mesh for Sierra, adjusting the bodywork, separating moving parts and fitting them to the game’s vehicle system. No endorsement by the original creator is implied.

UNDER the SAND belongs to IndieMax. Mod design by Baron, with implementation and testing assistance from OpenAI Codex (GPT-6). Third-party model and texture rights remain with their owners.
