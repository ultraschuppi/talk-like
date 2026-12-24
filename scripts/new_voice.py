#!/usr/bin/env python3
"""Create a new voice from template/ and register it.

Usage: python3 scripts/new_voice.py <slug> "<one-sentence description>"
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def dump(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    slug, description = sys.argv[1], " ".join(sys.argv[2].split())
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug) or slug.startswith("talk-like"):
        sys.exit("slug: lowercase letters, digits and hyphens, without the talk-like- prefix")
    if not description or ": " in description or " #" in description or not description[0].isalnum():
        sys.exit('description: start with a letter or digit, and avoid ": " and " #" (they break the YAML header)')
    if description[-1] not in ".!?":
        description += "."

    name = f"talk-like-{slug}"
    plugin = ROOT / "plugins" / name
    if plugin.exists():
        sys.exit(f"{name} already exists")

    skill = plugin / "skills" / name / "SKILL.md"
    skill.parent.mkdir(parents=True)
    text = (ROOT / "template" / "SKILL.md").read_text(encoding="utf-8")
    skill.write_text(
        text.replace("{{slug}}", slug).replace("{{description}}", description), encoding="utf-8"
    )

    manifest = plugin / ".claude-plugin" / "plugin.json"
    manifest.parent.mkdir()
    dump(manifest, {"name": name, "version": "0.1.0", "description": description, "license": "MIT"})

    market = ROOT / ".claude-plugin" / "marketplace.json"
    data = json.loads(market.read_text(encoding="utf-8"))
    data["plugins"].append(
        {
            "name": name,
            "description": description,
            "source": f"./plugins/{name}",
            "category": "productivity",
        }
    )
    dump(market, data)

    print(f"created {skill.relative_to(ROOT)}")
    print("next: replace every TODO, add a row to the README table, run python3 scripts/check.py")


if __name__ == "__main__":
    main()
