#!/usr/bin/env python3
"""Extract a definitive, verified token + class inventory from the downloaded UX4G CSS tree."""
import os, re, json, sys
from collections import defaultdict, Counter

ROOT = sys.argv[1] if len(sys.argv) > 1 else "cdn-tree/cdn.ux4g.gov.in/UX4G@3.0.18"
DECL = re.compile(r"(--ux4g-[A-Za-z0-9\-]+)\s*:\s*([^;}]+)")
CLS = re.compile(r"\.(ux4g-[A-Za-z0-9_\-]+)")


def read(p):
    return open(p, encoding="utf-8", errors="ignore").read()


def strip_comments(t):
    return re.sub(r"/\*.*?\*/", "", t, flags=re.S)


files = []
for dp, _, fns in os.walk(ROOT):
    for fn in fns:
        if fn.endswith(".css"):
            files.append(os.path.join(dp, fn))

tokens_by_layer = defaultdict(dict)   # layer -> name -> value
token_file = {}                        # name -> defining file
classes_by_file = defaultdict(set)
all_classes = set()
token_usage = Counter()
root_declared = set()

# Canonical token values are the ones declared in :root. Component and layout
# stylesheets also set --ux4g-* inside modifier classes (e.g. .ux4g-gutter-none);
# those are local overrides, not the token's value. So: pass 1 takes every :root
# declaration across the whole tree, pass 2 only fills genuine gaps.
parsed = []
for fp in sorted(files):
    rel = os.path.relpath(fp, ROOT)
    layer = rel.split(os.sep)[0] if os.sep in rel else "root"
    txt = strip_comments(read(fp))
    parsed.append((rel, layer, txt))
    for m in re.findall(r"var\(\s*(--ux4g-[A-Za-z0-9\-]+)", txt):
        token_usage[m] += 1
    for c in CLS.findall(txt):
        classes_by_file[rel].add(c)
        all_classes.add(c)

for rel, layer, txt in parsed:                      # pass 1 — :root only
    for m in re.finditer(r":root[^{]*\{([^}]*)\}", txt, re.S):
        for name, val in DECL.findall(m.group(1)):
            if name in root_declared:
                continue
            root_declared.add(name)
            token_file[name] = rel
            tokens_by_layer[layer][name] = " ".join(val.split())

for rel, layer, txt in parsed:                      # pass 2 — gap fill
    for name, val in DECL.findall(txt):
        if name in root_declared or name in token_file:
            continue
        token_file[name] = rel
        tokens_by_layer[layer][name] = " ".join(val.split())

# component / pattern / utility inventories from filenames
def inv(sub):
    d = os.path.join(ROOT, sub)
    if not os.path.isdir(d):
        return []
    out = []
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".css"):
            rel = os.path.join(sub, fn)
            out.append({"file": fn, "classes": sorted(classes_by_file.get(rel, []))})
    return out

report = {
    "css_files": len(files),
    "total_tokens_defined": len(token_file),
    "total_ux4g_classes": len(all_classes),
    "tokens_by_layer": {k: dict(sorted(v.items())) for k, v in sorted(tokens_by_layer.items())},
    "token_counts_by_layer": {k: len(v) for k, v in sorted(tokens_by_layer.items())},
    "most_used_tokens": token_usage.most_common(40),
    "components": inv("components"),
    "patterns": inv("pattern"),
    "utilities": inv("utilities"),
    "layout": inv("layout"),
    "foundations": inv("foundations"),
}
json.dump(report, open("extract-ux4g.json", "w"), indent=1)

print(f"css files          : {report['css_files']}")
print(f"tokens defined     : {report['total_tokens_defined']}")
print(f"ux4g-* classes     : {report['total_ux4g_classes']}")
print("tokens by layer    :", report["token_counts_by_layer"])
print(f"components         : {len(report['components'])}")
print(f"patterns           : {len(report['patterns'])}")
print(f"utilities          : {len(report['utilities'])}")

# verify claimed names
claims = ["--ux4g-space-xs", "--ux4g-space-sm", "--ux4g-space-md", "--ux4g-space-lg",
          "--ux4g-space-xl", "--ux4g-space-4xl", "--ux4g-radius-sm", "--ux4g-radius-md",
          "--ux4g-radius-lg", "--ux4g-radius-xl", "--ux4g-radius-full",
          "--ux4g-shadow-sm", "--ux4g-shadow-md", "--ux4g-shadow-lg", "--ux4g-shadow-xl",
          "--ux4g-shadow-2xl", "--ux4g-color-primary", "--ux4g-color-surface",
          "--ux4g-color-on-surface", "--ux4g-color-error", "--ux4g-font-family-sans",
          "--ux4g-font-size-sm", "--ux4g-font-size-base", "--ux4g-font-size-lg"]
print("\n=== llms-full.txt claimed token names: DEFINED? ===")
for c in claims:
    where = token_file.get(c)
    print(f"  {c:34s} {'DEFINED in ' + where if where else 'NOT DEFINED ANYWHERE'}")
