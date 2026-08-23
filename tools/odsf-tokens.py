"""Project ODSF foundation tokens to styles/tokens.css.

This is `/odsf token`. The `tokens` frontmatter on each foundation concept is
the source of truth; `tokens.css` is a mechanical projection of it, where token
path `a.b` becomes the custom property `--a-b`. Run after changing any
foundation's tokens, and never hand-edit the stylesheet.

    python tools/odsf-tokens.py design/system

Component tokens are deliberately not projected. A component references
foundation tokens with `{group.name}` and becomes a rule in components.css that
consumes the custom property, so only foundations own properties.
"""
import pathlib
import sys

import yaml

BUNDLE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "design/system")
FOUNDATIONS = BUNDLE / "foundations"
OUT = BUNDLE / "styles" / "tokens.css"

HEADER = """/* Generated projection of the foundation tokens. Do not hand-edit.
   Source of truth is the `tokens` frontmatter on each foundation concept;
   token path a.b becomes the custom property --a-b.
   Regenerate with: python tools/odsf-tokens.py */
:root {"""


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    return yaml.safe_load(text[3:end]) or {}


def main():
    if not FOUNDATIONS.is_dir():
        sys.exit(f"no foundations directory at {FOUNDATIONS}")

    lines = [HEADER]
    seen = {}
    for concept in sorted(FOUNDATIONS.glob("*.md")):
        if concept.name == "index.md":
            continue
        groups = frontmatter(concept).get("tokens") or {}
        for group, entries in groups.items():
            lines.append(f"  /* {group} — {concept.stem} */")
            for name, value in entries.items():
                prop = f"--{group}-{name}"
                if prop in seen:
                    sys.exit(f"duplicate token {prop}: {seen[prop]} and {concept.name}")
                seen[prop] = concept.name
                lines.append(f"  {prop}: {value};")
    lines.append("}")
    css = "\n".join(lines) + "\n"

    before = OUT.read_text(encoding="utf-8") if OUT.is_file() else ""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(css, encoding="utf-8")
    verb = "unchanged" if css == before else "written"
    print(f"{OUT}: {len(seen)} tokens, {verb}")


if __name__ == "__main__":
    main()
