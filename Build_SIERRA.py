"""Build or install the canonical Sierra '98 and '99 v0.8.18 PAK."""

import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
from tempfile import TemporaryDirectory

from PakKit import CookedBlueprint, make_patch_pak, read_base_assets
from TunnelSpawns import TUNNEL, VERSION, patch_tunnel


ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
RELEASE = f"UnderTheSand_SIERRA98_v{VERSION}_2_P.pak"
RELEASE_SHA256 = "b727efeeabe5522be5cc1d11701dc5ae367320fb5cdb5e72944e365db5c397eb"
STOCK_PAK = Path("UnderTheSandREDUX/Content/Paks/UnderTheSandREDUX-WindowsNoEditor.pak")


def load_assets():
    names = json.loads((ASSETS / "manifest.json").read_text(encoding="utf-8"))
    if len(names) != 78 or len(set(names)) != len(names):
        raise ValueError("The v0.8.18 asset manifest is incomplete or contains duplicate paths.")

    assets = {}
    for name in names:
        path = PurePosixPath(name)
        if path.parts[:2] != ("UnderTheSandREDUX", "Content") or ".." in path.parts:
            raise ValueError(f"Invalid asset path: {name}")
        assets[name] = (ASSETS / path).read_bytes()
    return assets


def rebuild_tunnel(assets, game):
    header, exports = TUNNEL + ".uasset", TUNNEL + ".uexp"
    stock = read_base_assets(game / STOCK_PAK, {}, optional_paths=(header, exports))
    if header not in stock or exports not in stock:
        raise ValueError("The stock tunnel Blueprint was not found in the base game PAK.")
    package = CookedBlueprint(stock[header], stock[exports])
    patch_tunnel(package)
    assets[header] = bytes(package.header)
    assets[exports] = bytes(package.exports)


def build(game=None):
    assets = load_assets()
    if game is not None:
        rebuild_tunnel(assets, game)
    pak = make_patch_pak(assets)
    if sha256(pak).hexdigest() != RELEASE_SHA256:
        raise ValueError("The rebuilt PAK does not match the canonical Sierra v0.8.18 release.")
    return pak


def install(pak, game):
    with TemporaryDirectory(prefix="sierra-build-") as folder:
        source = Path(folder) / RELEASE
        source.write_bytes(pak)
        cmd = ["powershell.exe", "-NoLogo", "-NoProfile", "-ExecutionPolicy", "Bypass",
               "-File", str(ROOT / "Install.ps1"), "-SourcePak", str(source)]
        if game is not None:
            cmd.extend(["-GameFolder", str(game.resolve())])
        return subprocess.run(cmd, check=False).returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, help="UNDER the SAND installation folder")
    parser.add_argument("--install", action="store_true", help="install the verified PAK")
    parser.add_argument("--rebuild-tunnel", action="store_true", help="regenerate the tunnel Blueprint using the stock game PAK")
    parser.add_argument("--version", action="version", version=VERSION)
    args = parser.parse_args()
    if args.rebuild_tunnel and args.game is None:
        parser.error("--rebuild-tunnel requires --game")

    try:
        pak = build(args.game if args.rebuild_tunnel else None)
        if args.install:
            return install(pak, args.game)
        destination = ROOT / RELEASE
        destination.write_bytes(pak)
        print(f"Built {destination.name}")
        return 0
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
