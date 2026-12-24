#!/usr/bin/env python3
"""Check that every voice follows the shared format. Taste is not checked."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = ["Scope", "Language", "Rules", "Examples", "Drop the voice"]
MIN_EXAMPLES = 5


def check_skill(name, path):
    text = path.read_text(encoding="utf-8")
    head = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not head:
        return ["SKILL.md needs a frontmatter block with name and description"]
    errors = []
    meta = dict(re.findall(r"^(\w+): *(.+)$", head[1], re.M))
    if meta.get("name") != name:
        errors.append(f"frontmatter name must be {name}")
    if ' mode"' not in meta.get("description", ""):
        errors.append('description must name the trigger, like "<name> mode"')

    parts = re.split(r"^## (.+)$", head[2], flags=re.M)
    sections = {title.strip(): body for title, body in zip(parts[1::2], parts[2::2])}
    for title in SECTIONS:
        if not sections.get(title, "").strip():
            errors.append(f'section "## {title}" is missing or empty')
    if '"stop ' not in sections.get("Scope", ""):
        errors.append('Scope must say how to turn it off, like "stop <name>"')
    count = len(re.findall(r"^- ", sections.get("Examples", ""), re.M))
    if count < MIN_EXAMPLES:
        errors.append(f"Examples needs at least {MIN_EXAMPLES} list items, found {count}")
    if re.search(r"\bTODO\b|\{\{", text):
        errors.append("template placeholders are left (TODO or {{...}})")
    return errors


def main():
    problems = []
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    listed = [p["name"] for p in market["plugins"]]
    entries = {p["name"]: p for p in market["plugins"]}
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    folders = sorted(p.name for p in (ROOT / "plugins").iterdir() if p.is_dir())

    for name in sorted({n for n in listed if listed.count(n) > 1}):
        problems.append((name, "listed twice in marketplace.json"))
    for name in sorted(set(listed) - set(folders)):
        problems.append((name, "in marketplace.json, but has no folder in plugins/"))

    for name in folders:
        plugin = ROOT / "plugins" / name
        if not re.fullmatch(r"talk-like-[a-z0-9]+(-[a-z0-9]+)*", name):
            problems.append((name, "folder must be talk-like-<name>, lowercase with hyphens"))
        if name not in entries:
            problems.append((name, "missing in .claude-plugin/marketplace.json"))
        elif entries[name].get("source") != f"./plugins/{name}":
            problems.append((name, f"marketplace source must be ./plugins/{name}"))
        if f"| `{name}` |" not in readme:
            problems.append((name, "missing in the README table"))

        manifest = plugin / ".claude-plugin" / "plugin.json"
        try:
            data = json.loads(manifest.read_text(encoding="utf-8"))
            if data.get("name") != name:
                problems.append((name, f"plugin.json name must be {name}"))
            for key in ("version", "description"):
                if not data.get(key):
                    problems.append((name, f"plugin.json needs a {key}"))
        except (OSError, ValueError) as error:
            problems.append((name, f"plugin.json is missing or broken: {error}"))

        skill = plugin / "skills" / name / "SKILL.md"
        if skill.is_file():
            problems += [(name, e) for e in check_skill(name, skill)]
        else:
            problems.append((name, f"skills/{name}/SKILL.md is missing"))

    for name, message in problems:
        print(f"{name}: {message}")
    if problems:
        sys.exit(1)
    print(f"ok, {len(folders)} voices")


if __name__ == "__main__":
    main()
