#!/usr/bin/env python3
"""Raise one plugin's version everywhere it is written.

Usage:
	scripts/bump.py PLUGIN [patch|minor|major]

The default is patch. The script writes the new version to the plugin's two
plugin.json files and to its entry in all three marketplace files.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKETPLACES = [".claude-plugin/marketplace.json", ".cursor-plugin/marketplace.json", ".agents/plugins/marketplace.json"]


def write(path: Path, data: dict) -> None:
	path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def main() -> int:
	if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] not in ("patch", "minor", "major")):
		print(__doc__.strip(), file=sys.stderr)
		return 2
	plugin = sys.argv[1]
	part = sys.argv[2] if len(sys.argv) == 3 else "patch"
	folder = ROOT / plugin
	if not (folder / "plugin.json").is_file():
		print(f"{plugin}/plugin.json does not exist", file=sys.stderr)
		return 2

	major, minor, patch = (int(n) for n in json.loads((folder / "plugin.json").read_text())["version"].split("."))
	new = {
		"major": f"{major + 1}.0.0",
		"minor": f"{major}.{minor + 1}.0",
		"patch": f"{major}.{minor}.{patch + 1}",
	}[part]

	for manifest in [folder / "plugin.json", folder / ".claude-plugin" / "plugin.json"]:
		data = json.loads(manifest.read_text())
		data["version"] = new
		write(manifest, data)
	for marketplace in MARKETPLACES:
		path = ROOT / marketplace
		data = json.loads(path.read_text())
		entries = [entry for entry in data["plugins"] if entry["name"] == plugin]
		if not entries:
			print(f"{marketplace} has no entry for {plugin}", file=sys.stderr)
			return 1
		entries[0]["version"] = new
		write(path, data)

	print(f"{plugin} {new}")
	return 0


if __name__ == "__main__":
	sys.exit(main())
