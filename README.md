# SIERRA '98 & SIERRA '99

**v1.0.5** adds two full-size pickups to **UNDER the SAND**. Outfit them with game accessories and bring them home between trips.

[Download the installer source ZIP](https://github.com/21baronth/utssierra/archive/refs/heads/main.zip) · [Sierra Inspector](https://sierra-inspector.thanauer.chatgpt.site/) · [Changelog](CHANGELOG.md)

## The trucks

| Vehicle | Bodywork | Discovery |
| --- | --- | --- |
| **SIERRA '98** | Angular GMT400-style pickup | Managed by UTTAF when its Sierra spawn rules are available |
| **SIERRA '99** | Restored extended-cab bodywork from the v0.5.22 model | Managed by UTTAF when its Sierra spawn rules are available |

Each truck has its own vehicle and panel IDs, so both can be owned in the same save. Roadside discovery and any fixed world spawn locations come from UTTAF. The standalone Sierra PAK includes manual test bindings.

## Features

- **Working pickups.** Open the doors, hood, tailgate, fuel cap and cross-bed toolbox. The windshield can be fitted and removed through the game's item interactions.
- **Cab and bed details.** Both cabins have a working cassette radio and six cassette slots. The bed has rails, cargo collision and a toolbox lid with opening and closing sounds.
- **Lights and accessories.** Headlights, rear running lights, brakes, reverse lamps and hazard indicators function in game. Fit compatible accessories to the guard, roof light, spoiler, shovel and exterior holder mounts.
- **Powertrain and towing.** Both trucks use the VRUM550M engine and support the stock trailer coupling. Their steering and suspension are tuned for highway and gravel driving.
- **Save and Return Home.** Both trucks persist in the same save. The Sierra mod registers the trucks for saving. UTTAF can assign home parking bays when its parking feature is enabled.

## Install on Windows

1. Close the game and extract the entire ZIP, including the `assets` folder.
2. Run `Install.cmd`. It requires **Python 3.9 or later**.
3. If the game folder is in a custom Steam library, drag the **UNDER the SAND** folder onto `Install.cmd` or enter it when prompted.

The installer builds the mod PAK, verifies its checksum, and moves earlier Sierra PAKs to `UnderTheSandREDUX\Content\SierraBackups`. The game mounts the PAK directly. Save files are left intact.

### Compatibility

- **Game baseline:** Windows, Steam build **24481784** (Update #35).
- **Baron's Under the Tweaks and Fixes:** Use a UTTAF build compatible with your installed vehicles. If UTTAF supplies a merged player Blueprint, that Blueprint must include the updated Sierra bindings. Use the [Tweaks & Fixes repository](https://github.com/21baronth/uttaf).
- **Other mods:** packages that replace Sierra vehicle classes, the player Blueprint or the Return Home controller may require a merged compatibility patch.

### Uninstall

Close the game and move `UnderTheSand_SIERRA98_v1.0.5_2_P.pak` out of `UnderTheSandREDUX\Content\Paks`. Keep a backup of any save containing a Sierra if you plan to load that save without the mod. If UTTAF is installed, rebuild it after removing Sierra.

## Build from source

Run `py -3 Build_SIERRA.py` from the extracted folder to build the PAK next to the script. The builder uses the manifest in `assets` and verifies the release checksum. The vehicle meshes and Blueprints are packaged as cooked Unreal assets.

## Credits

Sierra designs and gameplay direction by **21baronth**, with implementation assistance from **OpenAI Codex** and **Universal Modder**. UNDER the SAND and its game assets belong to their respective owners.
