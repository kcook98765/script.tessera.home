#!/usr/bin/env python3
"""Validate Tessera Home and build a deterministic Kodi ZIP."""

import argparse
import re
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree.ElementTree import ParseError, fromstring
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile, ZipInfo

from checkout import check_path, install_files

ROOT = Path(__file__).resolve().parents[1]
ADDON = "script.tessera.home"
REQUIRED = {"addon.xml", "LICENSE", "NOTICE.md", "README.md", "default.py", "add_to_tessera.py",
             "add_to_standalone.py", "resources/lib/launcher.py",
             "resources/skins/Default/1080i/ScriptTesseraHomeCanvas.xml",
             "resources/skins/Default/1080i/ScriptTesseraHomePicker.xml"}
VERSION = r"[0-9]+\.[0-9]+\.[0-9]+"


def validate_sources(root):
    files = install_files(root)
    missing = REQUIRED - files.keys()
    if missing:
        raise ValueError(f"Missing required files: {', '.join(sorted(missing))}")

    license_text = files["LICENSE"].read_text(encoding="utf-8")
    if ("GNU GENERAL PUBLIC LICENSE" not in license_text or "Version 2, June 1991" not in license_text
            or not files["NOTICE.md"].read_text(encoding="utf-8").strip()):
        raise ValueError("Expected the GPL v2 license text and artwork attribution notice")

    try:
        manifest = fromstring(files["addon.xml"].read_bytes())
    except ParseError as error:
        raise ValueError(f"addon.xml: {error}") from error
    version = manifest.get("version", "")
    if manifest.tag != "addon" or manifest.get("id") != ADDON:
        raise ValueError(f"addon.xml: expected <addon> with ID {ADDON}")
    if not re.fullmatch(VERSION, version):
        raise ValueError("addon.xml: expected a numeric major.minor.patch version")
    python = manifest.findall("requires/import[@addon='xbmc.python']")
    if (len(python) != 1 or not re.fullmatch(VERSION, python[0].get("version", ""))
            or python[0].get("optional", "false") != "false"):
        raise ValueError("addon.xml: expected a required xbmc.python dependency")
    scripts = manifest.findall("extension[@point='xbmc.python.script']")
    context = manifest.findall("extension[@point='kodi.context.item']/menu/item")
    if ([node.get("library") for node in scripts] != ["default.py"]
            or [node.get("library") for node in context] != ["add_to_tessera.py", "add_to_standalone.py"]):
        raise ValueError("addon.xml: unexpected script or context entry points")
    metadata = manifest.findall("extension[@point='xbmc.addon.metadata']")
    if len(metadata) != 1 or not metadata[0].findtext("license", "").strip():
        raise ValueError("addon.xml: expected one metadata extension with a license")
    assets = metadata[0].findall("assets")
    if len(assets) != 1 or any(len(assets[0].findall(tag)) != 1 for tag in ("icon", "fanart")):
        raise ValueError("addon.xml: expected an assets section with one icon and one fanart")
    seen = set()
    for asset in assets[0]:
        if asset.tag not in {"icon", "fanart", "screenshot", "banner", "clearlogo"} or len(asset):
            raise ValueError(f"addon.xml: unsupported metadata asset: {asset.tag}")
        name = (asset.text or "").strip()
        check_path(name)
        if name in seen:
            raise ValueError(f"addon.xml: duplicate metadata asset: {name}")
        if name not in files or not files[name].stat().st_size:
            raise ValueError(f"addon.xml: missing or empty metadata asset: {name}")
        seen.add(name)
    gallery = [(node.text or "").strip() for node in assets[0].findall("screenshot")]
    if len(gallery) > 10 or gallery != sorted(
            name for name in files if name.startswith("resources/screenshots/")):
        raise ValueError("addon.xml: expected the ordered screenshot gallery")

    for name, path in files.items():
        if name.endswith(".py"):
            try:
                compile(path.read_bytes(), name, "exec", dont_inherit=True)
            except SyntaxError as error:
                raise ValueError(f"{name}:{error.lineno}: {error.msg}") from error
        elif name.startswith('resources/skins/') and name.endswith('.xml'):
            try:
                fromstring(path.read_bytes())
            except ParseError as error:
                raise ValueError(f'{name}: {error}') from error
    return version, files


def validate_archive(output, files):
    expected = {f"{ADDON}/{name}": path for name, path in files.items()}
    with ZipFile(output) as package:
        names = [entry.orig_filename for entry in package.infolist()]
        for name in names:
            check_path(name)
        if len(names) != len(set(names)) or set(names) != expected.keys():
            raise ValueError(f"{output.name}: ZIP entries must match the {ADDON}/ source files")
        for name in names:
            if package.read(name) != expected[name].read_bytes():
                raise ValueError(f"{output.name}: ZIP entry differs from source: {name}")


def build(directory, version, files):
    directory.mkdir(parents=True, exist_ok=True)
    output = directory / f"{ADDON}-{version}.zip"
    with ZipFile(output, "x") as package:
        for name, path in files.items():
            entry = ZipInfo(f"{ADDON}/{name}", (2026, 11, 29, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            package.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
    validate_archive(output, files)
    digest = sha256(output.read_bytes()).hexdigest()
    return output, digest


def stage(output, directory):
    """Unpack the verified ZIP into a new tree for exact-package validation."""
    directory.mkdir(parents=True, exist_ok=False)
    with ZipFile(output) as package:
        for name in package.namelist():
            check_path(name)
            target = directory / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(package.read(name))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="validate and compare two temporary builds")
    mode.add_argument("--output-dir", type=Path, default=ROOT / "dist", help="write the install ZIP here")
    mode.add_argument("--stage-dir", type=Path, help="stage a verified install tree for static validation")
    args = parser.parse_args()
    try:
        version, files = validate_sources(ROOT)
        if args.check or args.stage_dir is not None:
            with TemporaryDirectory(prefix="tessera-home-") as temporary:
                output, digest = build(Path(temporary) / "first", version, files)
                _, second = build(Path(temporary) / "second", version, files)
                if digest != second:
                    raise ValueError("Repeated builds produced different ZIP checksums")
                if args.stage_dir is not None:
                    stage(output, args.stage_dir)
            print(f"Validated {ADDON} {version}: {len(files)} files under {ADDON}/")
            print("Two temporary ZIP builds match.")
        else:
            output, digest = build(args.output_dir, version, files)
            print(f"Built {output}")
        print(f"{digest}  {output.name}")
    except (OSError, ValueError, BadZipFile) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
