#!/usr/bin/env python3
"""Validate skill frontmatter and that every referenced reference file exists."""
import os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(HERE, "skills")
SKILLS = ["ux4g-design-system", "dbim-brand-identity", "gov-service-patterns",
          "indian-gov-web-ui"]
ok = True

for s in SKILLS:
    d = os.path.join(BASE, s)
    sk = os.path.join(d, "SKILL.md")
    print(f"\n=== {s} ===")
    if not os.path.isfile(sk):
        print("  ✗ SKILL.md MISSING")
        ok = False
        continue
    t = open(sk, encoding="utf-8").read()

    # frontmatter
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    if not m:
        print("  ✗ no YAML frontmatter")
        ok = False
        continue
    fm = m.group(1)
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name or not desc:
        print("  ✗ frontmatter missing name/description")
        ok = False
        continue
    if name.group(1).strip() != s:
        print(f"  ✗ name '{name.group(1).strip()}' != dir '{s}'")
        ok = False
    dl = len(desc.group(1).strip())
    print(f"  name        : {name.group(1).strip()}")
    print(f"  description : {dl} chars {'✓' if dl < 1024 else '✗ TOO LONG'}")
    print(f"  SKILL.md    : {len(t):,} chars, {len(t.splitlines())} lines")

    # referenced files
    files = set(os.listdir(d)) - {"SKILL.md"}
    refs = set(re.findall(r"`([A-Za-z0-9_\-]+\.(?:md|txt|json|csv))`", t))
    missing = {r for r in refs if r not in files and not r.startswith("llms")}
    # ignore names that are clearly external docs
    # names that refer to external/third-party files, not this skill's references
    EXTERNAL = {"llms.txt", "llms-full.txt", "buttons.md", "button.md",
                "book_config.js", "angular.json", "package.json", "styles.css",
                "index.css", "reset.css", "ux4g.css", "manifest.json"}
    missing = {r for r in missing if r not in EXTERNAL}
    for r in sorted(refs & files):
        sz = os.path.getsize(os.path.join(d, r))
        print(f"    ✓ {r}  ({sz:,} bytes)")
    for r in sorted(missing):
        print(f"    ✗ REFERENCED BUT MISSING: {r}")
        ok = False
    orphan = files - refs
    for o in sorted(orphan):
        print(f"    ! present but never referenced: {o}")

print("\n" + ("ALL SKILLS VALID" if ok else "VALIDATION FAILED"))
sys.exit(0 if ok else 1)
