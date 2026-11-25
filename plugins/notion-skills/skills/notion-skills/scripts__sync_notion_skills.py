#!/usr/bin/env python3
"""Copy skills from the Notion Agent Skills API into local skill folders.

Reads NOTION_API_KEY from the environment. Does not print the key.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import shutil
import tarfile
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.notion.com/v1/ai/plugins"
VERSION = "2026-03-11"
WORD_JOINER = "\u2060"
STATE_NAME = ".notion-skill-versions.json"


def request_json(url: str, token: str) -> dict:
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Notion-Version": VERSION,
        },
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode())


def list_plugins(token: str) -> list[dict]:
    plugins: list[dict] = []
    cursor = None
    while True:
        url = API + "?page_size=100"
        if cursor:
            url += "&start_cursor=" + urllib.request.quote(cursor)
        page = request_json(url, token)
        if page.get("object") != "list" or page.get("type") != "plugin":
            raise SystemExit("Notion did not return a plugin list.")
        plugins.extend(page.get("results") or [])
        if not page.get("has_more"):
            return plugins
        cursor = page.get("next_cursor")
        if not cursor:
            raise SystemExit("Notion said the list continues but sent no cursor.")


def download_plugin(token: str, plugin_id: str, dest: Path) -> None:
    info = request_json(f"{API}/{plugin_id}", token)
    if info.get("url") is None:
        raise SystemExit(f"Plugin {plugin_id} did not return a download URL.")
    with urllib.request.urlopen(info["url"]) as resp:
        data = resp.read()
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        tar.extractall(dest)


def merge_frontmatter(skill_md: Path) -> None:
    text = skill_md.read_text()
    text = text.replace(WORD_JOINER, "")
    sidecar = skill_md.parent / "cursor-frontmatter.yml"
    extra = sidecar.read_text() if sidecar.exists() else ""
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            front = parts[1]
            body = parts[2]
            if extra.strip() and extra.strip() not in front:
                front = front.rstrip() + "\n" + extra.strip() + "\n"
            text = "---" + front + "---" + body
    skill_md.write_text(text)


def install_tree(extracted: Path, folders: list[Path]) -> list[str]:
    names: list[str] = []
    for skill_md in extracted.rglob("SKILL.md"):
        name = skill_md.parent.name
        merge_frontmatter(skill_md)
        for folder in folders:
            target = folder / name
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(skill_md.parent, target)
        names.append(name)
    return names


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync Notion skills into folders.")
    parser.add_argument(
        "--dest",
        action="append",
        required=True,
        help="Folder that should contain one directory per skill. Repeat for each agent.",
    )
    args = parser.parse_args()
    token = os.environ.get("NOTION_API_KEY", "").strip()
    if not token:
        raise SystemExit("Set NOTION_API_KEY in the environment. Do not pass the key as an argument.")

    folders = [Path(item).expanduser() for item in args.dest]
    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)

    state_path = folders[0] / STATE_NAME
    state = json.loads(state_path.read_text()) if state_path.exists() else {"plugins": {}}
    try:
        plugins = list_plugins(token)
    except urllib.error.HTTPError as err:
        detail = err.read().decode()[:500]
        raise SystemExit(f"Plugin list failed ({err.code}). Local copies were left in place. {detail}")

    seen: dict[str, str] = {}
    changed = 0
    for plugin in plugins:
        plugin_id = plugin["id"]
        version_id = plugin["version_id"]
        seen[plugin_id] = version_id
        if state["plugins"].get(plugin_id, {}).get("version_id") == version_id:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            extracted = Path(tmp) / "plugin"
            download_plugin(token, plugin_id, extracted)
            names = install_tree(extracted, folders)
        state["plugins"][plugin_id] = {"version_id": version_id, "skills": names}
        changed += 1
        print(f"updated {plugin.get('name') or plugin_id}")

    # Drop skills we installed earlier whose plugin is gone. Only after a full list.
    removed: list[str] = []
    for plugin_id, saved in list(state["plugins"].items()):
        if plugin_id in seen:
            continue
        for name in saved.get("skills") or []:
            for folder in folders:
                target = folder / name
                if target.exists():
                    shutil.rmtree(target)
            removed.append(name)
        del state["plugins"][plugin_id]
    state_path.write_text(json.dumps(state, indent=2) + "\n")
    print(f"changed {changed}, removed {len(removed)}, plugins {len(plugins)}")


if __name__ == "__main__":
    main()
