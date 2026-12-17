# SIERRA ’98 and ’99 · v1.1.1

Unofficial community mod by 21baronth for **UNDER the SAND · Update 36 · Steam Windows build 27473603**.

Drive two full-size pickups with swappable panels, working accessories and cargo beds. Update 36 handles the primer prompt, sound and empty-can check.

[**PAK**](https://github.com/21baronth/utssierra/releases/download/v1.1.1/UnderTheSand_SIERRA98_v1.1.1_2_P.pak) · [**Windows installer**](https://github.com/21baronth/utssierra/releases/download/v1.1.1/utssierra_v1.1.1_Installer.zip) · [Mod Hub](https://21baronth.github.io/utsmods/) · [Screenshots and guide](https://21baronth.github.io/utsmods/sierra.html) · [Report a bug](https://21baronth.github.io/utsmods/report.html)

Read [IndieMax’s Modding Policy](https://steamcommunity.com/sharedfiles/filedetails/?id=3857664895) and our [policy notice](MODDING_POLICY.md) before using or distributing mods. A purchased copy of the game is required.

## Installation

1. Close the game and back up %LOCALAPPDATA%/UnderTheSandREDUX/Saved/SaveGames. Choose one download.
2. **Installer** · Extract the whole ZIP, run Install.cmd and confirm the game folder. The installer backs up recognized older versions.
3. **Manual** · Move earlier versions of this mod outside UnderTheSandREDUX/Content/Paks. Copy UnderTheSand_SIERRA98_v1.1.1_2_P.pak there without renaming it.

The manual PAK is for standalone use. With UTTAF Beta 15 or 15.1, run the SIERRA installer after UTTAF. It selects the matching compatibility PAK. Leave beta15.pak beside Install.ps1 when running the installer.

## The trucks

| Vehicle | Bodywork | Discovery |
| --- | --- | --- |
| **SIERRA '98** | Angular GMT400-style pickup | Managed by [UTTAF](https://21baronth.github.io/utsmods/tweaks-and-fixes.html) when its Sierra spawn rules are available |
| **SIERRA '99** | Restored extended-cab bodywork from the v0.5.22 model | Managed by [UTTAF](https://21baronth.github.io/utsmods/tweaks-and-fixes.html) when its Sierra spawn rules are available |

Each truck has its own vehicle and panel IDs, so both can be owned in the same save. Roadside discovery and any fixed world spawn locations come from [UTTAF](https://21baronth.github.io/utsmods/tweaks-and-fixes.html). The standalone Sierra PAK includes manual test bindings.

## Features

- **Working pickups.** Open the doors, hood, tailgate, fuel cap and cross-bed toolbox. The windshield can be fitted and removed through the game's item interactions.
- **Cab and bed details.** Both cabins have a working cassette radio and six cassette slots. The bed has rails, cargo collision and a toolbox lid with opening and closing sounds.
- **Lights and accessories.** Headlights, rear running lights, brakes, reverse lamps and hazard indicators function in game. Fit compatible accessories to the guard, roof light, spoiler, shovel and exterior holder mounts.
- **Powertrain and towing.** Both trucks use the VRUM550M engine and support the stock trailer coupling. Their steering and suspension are tuned for highway and gravel driving.
- **Save and Return Home.** Both trucks persist in the same save. The Sierra mod registers the trucks for saving. [UTTAF](https://21baronth.github.io/utsmods/tweaks-and-fixes.html) can assign home parking bays when its parking feature is enabled.

### Toolbox clearance

Both trucks check the lid’s path before closing. If cargo sticks out or blocks the swing, the lid stays open. Move the item and interact again. The check runs when you click, so keep the path clear during the animation.

## Combining all five mods

Only for UTTAF Beta 15.1, SIERRA 1.1.1 with its UTTAF compatibility file, Road Rituals 0.9.2, Wagon 0.3.11 with the UTTAFBeta14or15 return file, and Kangaroo 0.5.1 together. After installing those five, place the [combined compatibility PAK](https://github.com/21baronth/uttaf/releases/download/v2.0.0-beta15.1/UnderTheSand_BaronCombined_v36.1_35_P.pak) in Paks. It combines changes to the cat interactions and vehicle return logic. Remove the combined PAK before changing this set. Other combinations can conflict.

## Testing and rollback

An isolated game session loaded and wrote a test save with this mod. The complete five-mod setup loaded and saved three test profiles across restarts. These checks do not cover every interaction, full road trips or all combinations.

To roll back, close the game, move the new files out of Paks and restore the previous mods and matching save together. Avoid loading your only save without its required mods.

## SHA-256 checksums

- UnderTheSand_SIERRA98_v1.1.1_2_P.pak  
  270092d9a0146e8024cd58b1cdd0ed776719cc7cda7398c1fbe665df2d274368
- utssierra_v1.1.1_Installer.zip  
  b5496ce5b8826e41d72144811c52f0f988dc3275ed168f653761394d9dceabfd

## Credits

Original 3D model · [Chevy Silverado 1500 1998 Offroader](https://sketchfab.com/3d-models/chevy-silverado-1500-1998-offroader-a860d3dda964454f8fc3c692bfd8cf08) by [David_Holiday](https://sketchfab.com/David_Holiday) on Sketchfab. Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Baron adapted the mesh for SIERRA, adjusting the bodywork, separating moving parts and fitting them to the game’s vehicle system. No endorsement by the original creator is implied.

UNDER the SAND belongs to IndieMax. Mod design by Baron, with implementation and testing assistance from OpenAI Codex. Third-party model and texture rights remain with their owners.
