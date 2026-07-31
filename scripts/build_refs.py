#!/usr/bin/env python3
"""Generate curated reference markdown for the skills from the verified corpus."""
import json, os, re, collections

R = json.load(open("extract-ux4g.json"))
OUT = "refs"
os.makedirs(OUT, exist_ok=True)

TOK = R["tokens_by_layer"]
prim = TOK.get("tokens", {})
sem = TOK.get("semantic", {})
theme = TOK.get("themes", {})


def natkey(s):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", s)]


def group(names, pat):
    sel = [k for k in names if re.match(pat, k)]
    return {k: names[k] for k in sorted(sel, key=natkey)}


def table(d, cols=("Token", "Value")):
    out = [f"| {cols[0]} | {cols[1]} |", "|---|---|"]
    for k, v in d.items():
        out.append(f"| `{k}` | `{v}` |")
    return "\n".join(out)


# ---------------- TOKENS ----------------
lines = ["# UX4G v3.0.18 — verified token reference", "",
         "Every value below was extracted from the shipped CSS at",
         "`https://cdn.ux4g.gov.in/UX4G@3.0.18/` (145 files) on 30 Jul 2026.",
         "Nothing here is recalled or inferred.", "",
         f"**{R['total_tokens_defined']} custom properties** are defined across the tree:",
         ""]
for k, v in sorted(R["token_counts_by_layer"].items(), key=lambda x: -x[1]):
    lines.append(f"- `{k}/` — {v} tokens")

lines += ["", "---", "", "## The two-layer model", "",
          "UX4G defines **primitive** tokens (raw values, numeric names) in `tokens/`, then a",
          "**semantic** layer in `semantic/` that aliases them to intent-named tokens.",
          "**Use the semantic layer in application code.** Primitives are the palette that",
          "semantics are built from.", "", "---", ""]

SECTIONS = [
    ("Spacing — primitive scale", prim, r"--ux4g-space-",
     "Irregular by design: note the 6px and 20px steps, and the 360px top step."),
    ("Spacing — semantic (use these)", sem, r"--ux4g-(padding|margin|inline|stack|section|spacing)-",
     "UX4G uses an **inline / stack / section** spacing model, not a single t-shirt scale.\n"
     "`inline-*` = horizontal rhythm, `stack-*` = vertical rhythm, `section-*` = page bands."),
    ("Radius — primitive", prim, r"--ux4g-radius-", None),
    ("Radius — semantic", sem, r"--ux4g-radius-", None),
    ("Typography — primitive", prim, r"--ux4g-(size|line-height|font-)", None),
    ("Typography — semantic", sem, r"--ux4g-(fs|lh|fw|ff|ta|tt|tw|wb)(-|$)",
     "Font size is `--ux4g-fs-<px>`, line height `--ux4g-lh-<px>`, weight `--ux4g-fw-<name>`."),
    ("Elevation / shadow", sem, r"--ux4g-shadow-",
     "Levels are `l0`–`l4`. There is **no** `--ux4g-shadow-sm/md/lg`."),
    ("Layout — breakpoints, containers, gutters", prim, r"--ux4g-(bp|container|gutter|grid)-", None),
    ("Z-index", prim, r"--ux4g-z-", None),
    ("Border", sem, r"--ux4g-border-(width|color)-", None),
    ("Background — semantic", sem, r"--ux4g-bg-", None),
    ("Text colour — semantic", sem, r"--ux4g-text-", None),
    ("Icon colour — semantic", sem, r"--ux4g-icon-", None),
]

for title, src, pat, note in SECTIONS:
    d = group(src, pat)
    if not d:
        continue
    lines += [f"## {title}", ""]
    if note:
        lines += [note, ""]
    lines += [table(d), ""]

# dark theme
if theme:
    lines += ["## Dark theme overrides", "",
              "Applied via `data-theme=\"dark\"` on `<html>`.", "", table(theme), ""]

open(os.path.join(OUT, "ux4g-tokens.md"), "w").write("\n".join(lines))
print("tokens ref:", len("\n".join(lines)), "chars")

# ---------------- COMPONENTS ----------------
cl = ["# UX4G v3.0.18 — component & class inventory", "",
      f"Extracted from the shipped CSS: **{len(R['components'])} component stylesheets**, "
      f"**{R['total_ux4g_classes']} distinct `.ux4g-*` classes**.", "",
      "Class lists are the *actual selectors in the CSS*, so they are safe to use directly.", ""]
for c in R["components"]:
    name = c["file"].replace(".css", "")
    classes = c["classes"]
    cl += [f"## {name}", "", f"`components/{c['file']}` — {len(classes)} classes", ""]
    if classes:
        cl += ["```", "\n".join(classes), "```", ""]
open(os.path.join(OUT, "ux4g-components.md"), "w").write("\n".join(cl))
print("components ref:", len("\n".join(cl)), "chars")

# ---------------- PATTERNS + UTILITIES ----------------
pu = ["# UX4G v3.0.18 — patterns & utilities inventory", "",
      f"**{len(R['patterns'])} pattern stylesheets**, **{len(R['utilities'])} utility modules**,",
      f"**{len(R['layout'])} layout modules**.", "", "## Patterns", ""]
for p in R["patterns"]:
    pu.append(f"- `pattern/{p['file']}` — {len(p['classes'])} classes")
pu += ["", "## Utilities", ""]
for u in R["utilities"]:
    pu.append(f"- `utilities/{u['file']}` — {len(u['classes'])} classes")
pu += ["", "## Layout", ""]
for l in R["layout"]:
    pu += [f"- `layout/{l['file']}` — {len(l['classes'])} classes"]
    if l["classes"]:
        pu += ["", "```", "\n".join(l["classes"][:120]), "```", ""]
open(os.path.join(OUT, "ux4g-patterns-utilities.md"), "w").write("\n".join(pu))
print("patterns ref:", len("\n".join(pu)), "chars")
