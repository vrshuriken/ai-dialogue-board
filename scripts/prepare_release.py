"""Check the marketplace configuration and create a Claude skill ZIP. Update both plugin versions if a version is given."""

import argparse
import json
from pathlib import Path
import re
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "ai-dialogue-board"
PLUGIN = ROOT / "plugins" / NAME
SKILL = PLUGIN / "skills" / NAME
MANIFESTS = [PLUGIN / "plugin.json", PLUGIN / ".claude-plugin" / "plugin.json"]
CODEX_MARKET = ROOT / ".agents" / "plugins" / "marketplace.json"
CLAUDE_MARKET = ROOT / ".claude-plugin" / "marketplace.json"
SOURCE = f"./plugins/{NAME}"
VERSION_PATTERN = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate():
    manifests = [load_json(path) for path in MANIFESTS]
    if any(manifest["name"] != NAME for manifest in manifests):
        raise ValueError("The two plugin names must match the skill directory name.")

    for path in (CODEX_MARKET, CLAUDE_MARKET):
        market = load_json(path)
        entry = market["plugins"][0]
        source = entry["source"]
        if isinstance(source, dict):
            source = source["path"]
        if market["name"] != NAME or entry["name"] != NAME or source != SOURCE:
            raise ValueError(f"Marketplace name or plugin path is incorrect: {path}")

    if not (SKILL / "SKILL.md").is_file():
        raise ValueError(f"Missing SKILL.md in {SKILL}")

    return manifests


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", nargs="?", help="Plugin version to set, such as 0.1.1. Omit it to package the current version.")
    args = parser.parse_args()

    try:
        manifests = validate()
        current_versions = {manifest["version"] for manifest in manifests}
        if args.version is None and len(current_versions) != 1:
            raise ValueError("Plugin versions differ. Pass the intended version explicitly.")
        version = args.version or manifests[0]["version"]
        if not re.fullmatch(VERSION_PATTERN, version):
            raise ValueError("Use a version in MAJOR.MINOR.PATCH format.")

        output = Path(tempfile.mkdtemp(prefix="ai-dialogue-board-"))
        archive = shutil.make_archive(
            str(output / f"{NAME}-skill-v{version}"),
            "zip",
            root_dir=SKILL.parent,
            base_dir=SKILL.name,
        )

        for path, manifest in zip(MANIFESTS, manifests):
            if manifest["version"] != version:
                manifest["version"] = version
                content = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
                path.write_text(content, encoding="utf-8", newline="\n")
    except (OSError, ValueError, KeyError, IndexError, TypeError) as error:
        parser.exit(1, f"Release preparation failed: {error}\n")

    print(f"Plugin version: {version}")
    print(f"Claude skill ZIP: {archive}")


if __name__ == "__main__":
    main()
