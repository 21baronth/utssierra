# Sierra '98 and '99 v0.8.18

1. Close UNDER the SAND and extract the whole ZIP.
2. Run `Install.cmd` using Python 3.9 or newer. If Steam is installed in a
   different library, drag the game's installation folder onto `Install.cmd`.

The Python builder assembles the 78 cooked Unreal assets in `assets` into the
verified v0.8.18 PAK. The installer backs up superseded Sierra PAKs outside
the game's Paks directory. Saves are untouched. Tweaks & Fixes compatibility
patches are distributed separately.

Run `py -3 Build_SIERRA.py` to build a copy of the PAK without installing.
To also verify the tunnel source against the stock game files, run
`py -3 Build_SIERRA.py --rebuild-tunnel --game "D:\SteamLibrary\steamapps\common\UNDER the SAND"`.

`TunnelSpawns.py` contains the tunnel Blueprint patch source. The vehicle
meshes and the other game packages are included as cooked Unreal assets.
