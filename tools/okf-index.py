"""Refresh OKF index.md listings so each blurb is the target concept's description.

This is `/okf index`. A listing is a projection of the concept it points at, so
drift between the two is a defect rather than a style choice -- and
`okf-validate --drift` fails on it. Run after editing any `description`.

    python tools/okf-index.py docs
    python tools/okf-index.py design/system
"""
import pathlib
import re
import sys

BUNDLE = pathlib.Path(sys.argv[1])
ROW = re.compile(r"^(\s*\*\s*\[)([^\]]+)(\]\()([^)]+)(\)\s*-\s*)(.*)$")


def description_of(path: pathlib.Path):
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fm = text[3:end]
    m = re.search(r"^description:\s*(.+)$", fm, re.M)
    return m.group(1).strip() if m else None


changed = 0
for index in sorted(BUNDLE.rglob("index.md")):
    lines = index.read_text(encoding="utf-8").splitlines()
    out = []
    touched = False
    for line in lines:
        m = ROW.match(line)
        if not m:
            out.append(line)
            continue
        target = (index.parent / m.group(4)).resolve()
        desc = description_of(target)
        if desc and desc != m.group(6):
            out.append(f"{m.group(1)}{m.group(2)}{m.group(3)}{m.group(4)}{m.group(5)}{desc}")
            touched = True
        else:
            out.append(line)
    if touched:
        index.write_text("\n".join(out) + "\n", encoding="utf-8")
        changed += 1
        print(f"refreshed {index.relative_to(BUNDLE)}")

print(f"\n{changed} index file(s) refreshed")
