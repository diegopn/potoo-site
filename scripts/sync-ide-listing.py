#!/usr/bin/env python3
"""Sync the public listing and screenshots from a Potoo IDE release checkout."""

import argparse
import json
from pathlib import Path
import re
import tomllib

SITE = Path(__file__).resolve().parents[1]
LOCALES = {"pt-BR": "pt-br", "en": "en-us", "es": "es-es"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ide", type=Path, help="Potoo IDE checkout at the release tag")
    parser.add_argument("--check", action="store_true", help="Report differences without writing")
    args = parser.parse_args()

    source = json.loads((args.ide / "packaging/stores/listings.json").read_text())
    version = tomllib.loads((args.ide / "Cargo.toml").read_text())["package"]["version"]
    listing = {lang: {key: source["locales"][code][key] for key in ("summary", "description")}
               for lang, code in LOCALES.items()}
    listing["screenshots"] = []
    files = {}
    for shot in source["screenshots"]:
        name = Path(shot["path"]).name
        listing["screenshots"].append({"file": name, "captions": {
            lang: shot["captions"][code] for lang, code in LOCALES.items()
        }})
        files[SITE / "src/assets/images/ide" / name] = (args.ide / shot["path"]).read_bytes()
    files[SITE / "_data/ide_listing.json"] = (
        json.dumps(listing, ensure_ascii=False, indent=2) + "\n").encode()
    config = SITE / "_config.yml"
    text, count = re.subn(r'^potoo_release_version: ".*"$',
                          f'potoo_release_version: "{version}"', config.read_text(), flags=re.M)
    if count != 1:
        raise SystemExit("Release version setting not found")
    files[config] = text.encode()

    changed = []
    for path, content in files.items():
        if path.exists() and path.read_bytes() == content:
            continue
        changed.append(path.relative_to(SITE))
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    for path in changed:
        print(path)
    return int(args.check and bool(changed))


if __name__ == "__main__":
    raise SystemExit(main())
