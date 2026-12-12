"""Build or install the canonical Sierra '98 and '99 v1.0.5 PAK."""

import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
from tempfile import TemporaryDirectory

from PakKit import make_patch_pak


ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
VERSION = "1.0.5"
RELEASE = f"UnderTheSand_SIERRA98_v{VERSION}_2_P.pak"
RELEASE_SHA256 = "4d2089554f4ef8e8e8ae129b2040e8afc4f97e85ec5e0ad3e9f5118233519d97"


def load_assets():
    names = json.loads((ASSETS / "manifest.json").read_text(encoding="utf-8"))
    if len(names) != 75 or len(set(names)) != len(names):
        raise ValueError("The v1.0.5 asset manifest is incomplete or contains duplicate paths.")

    assets = {}
    for name in names:
        path = PurePosixPath(name)
        if path.parts[:2] != ("UnderTheSandREDUX", "Content") or ".." in path.parts:
            raise ValueError(f"Invalid asset path: {name}")
        assets[name] = (ASSETS / path).read_bytes()
    return assets


def build():
    assets = load_assets()
    pak = make_patch_pak(assets)
    if sha256(pak).hexdigest() != RELEASE_SHA256:
        raise ValueError("The rebuilt PAK does not match the canonical Sierra v1.0.5 release.")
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
    parser.add_argument("--version", action="version", version=VERSION)
    args = parser.parse_args()

    try:
        pak = build()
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
