#!/usr/bin/env python3
"""Fail when the Factory skill drops a decided Ship rule."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"

SHIP_RULE = (
    'an explicit "ship it" authorizes factory to merge and release the change to production '
    "once required checks pass, verify meets the approved criteria, and blast radius supports releasing the change."
)
CLEANUP_RULE = "factory deletes the merged task's remote branch by default when it is safe to remove."


def normalize(text: str) -> str:
    return (
        text.replace("\u201c", '"')
        .replace("\u201d", '"')
        .replace("\u2018", "'")
        .replace("\u2019", "'")
        .lower()
    )


def frontmatter(text: str) -> str:
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    if end == -1:
        return ""
    return text[3:end]


def factory_skills() -> list[Path]:
    found: list[Path] = []
    if not SKILLS.exists():
        return found
    for path in SKILLS.rglob("SKILL.md"):
        if "factory-playbook-design-draft" in frontmatter(path.read_text()):
            found.append(path)
    return found


def main() -> int:
    files = factory_skills()
    if not files:
        print("Factory skill is missing. Expected a SKILL.md named factory-playbook-design-draft.", file=sys.stderr)
        return 1
    failed = False
    for path in files:
        text = normalize(path.read_text())
        relative = path.relative_to(ROOT.parents[1])
        if SHIP_RULE not in text:
            print(f"{relative} is missing the production release rule for ship it.", file=sys.stderr)
            failed = True
        if CLEANUP_RULE not in text:
            print(f"{relative} is missing the default remote-branch cleanup rule.", file=sys.stderr)
            failed = True
        if SHIP_RULE in text and CLEANUP_RULE in text:
            print(f"Factory ship rules are present in {relative}.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
