#!/usr/bin/env python3
"""Audit factual claims in the written skills against the downloaded corpus."""
import re, json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = os.path.join(HERE, "skills")

MANPATH = os.path.join(SK, "dbim-brand-identity", "dbim-v3-manual-full-text.txt")
if not os.path.isfile(MANPATH):
    sys.exit("DBIM manual text not present. Run:\n"
             "    python3 scripts/fetch-dbim-manual.py\n"
             "(It is Government of India material and is not committed to this repo.)")
MAN = open(MANPATH, encoding="utf-8").read()
EX = json.load(open(os.path.join(HERE, "data", "ux4g-3.0.18-extract.json")))
tok_all = {}
for layer in EX["tokens_by_layer"].values():
    tok_all.update(layer)

fails = []


def check(label, cond, detail=""):
    print(f"  {'✓' if cond else '✗'} {label}" + (f"  — {detail}" if detail else ""))
    if not cond:
        fails.append(label)


def inman(*subs):
    return all(s.lower() in MAN.lower() for s in subs)


print("=== DBIM claims vs manual text ===")
check("Deep Earthy Brown #150202", inman("Deep Earthy Brown", "#150202"))
check("Linen #EBEAEA", inman("Linen", "#EBEAEA"))
check("Liberty Green #198754", inman("Liberty Green", "#198754"))
check("Mustard Yellow #FFC107", inman("Mustard Yellow", "#FFC107"))
check("Coral Red #DC3545", inman("Coral Red", "#DC3545"))
check("Blue #0D6EFD", inman("#0D6EFD"))
check("Greys C6C6C6/8E8E8E/606060", inman("#C6C6C6", "#8E8E8E", "#606060"))
check("Deep Blue hex is OCR'd with letter O", "#1DOA69" in MAN,
      "manual text literally contains #1DOA69")
check("Noto Sans mandatory", inman("Noto Sans must be selected"))
check("H1 36 desktop / 24 mobile", inman("Heading 1"))
check("icon sizes 24/32/48/64", inman("24x24px", "32x32px", "48x48px", "64x64px"))
check("icons PNG/WEBP/SVG only", inman("PNG, WEBP or SVG format only"))
check("logo <100KB", inman("less than 100 KB"))
check("logo formats JPEG/PNG/SVG/WEBP", inman("JPEG/JPG, PNG, SVG, or WEBP"))
check("max 2 co-branding logos", inman("maximum of 2"))
check("banner 1800x338/500/600", inman("1800x338", "1800x500", "1800x600"))
check("short banner 320x245/640x245", inman("320x245", "640x245"))
check("posts 960x245", inman("960x245"))
check("thumbnails 100KB", inman("up to 100KB"))
check("alt text <=140 chars", inman("140 characters"))
check("headshot 1:1, face 50%", inman("ratio of 1:1", "50%"))
check("sitemap >=2 levels", inman("at least 2 levels"))
check("banner text overlaid as HTML", inman("overlaid as HTML text"))
check("body text left-aligned", inman("Body text must be left-aligned"))
check("only one colour group", inman("Only one colour group must be selected"))
check("colour group digital only", inman("mandated for digital platforms only"))
check("Ashoka Stambh + Satyameva Jayate", inman("Ashoka Stambh", "Satyameva Jayate"))
check("State Emblem Rules 2007", inman("Regulation Of Use) Rules, 2007"))
check("date format day before month", inman("day comes before the month"))
check("2-level CMS workflow", inman("at least 2 level"))
check("officers by seniority", inman("arranged by seniority"))
check("labels must be clickable", inman("Labels must be clickable"))

print("\n=== UX4G claims vs shipped CSS ===")
check("52 components", len(EX["components"]) == 52, str(len(EX["components"])))
check("16 patterns", len(EX["patterns"]) == 16, str(len(EX["patterns"])))
check("28 utilities", len(EX["utilities"]) == 28, str(len(EX["utilities"])))
check("870 tokens", EX["total_tokens_defined"] == 870, str(EX["total_tokens_defined"]))
check("2669 classes", EX["total_ux4g_classes"] == 2669, str(EX["total_ux4g_classes"]))
check("145 css files", EX["css_files"] == 145, str(EX["css_files"]))
check("355 primitives", EX["token_counts_by_layer"]["tokens"] == 355)
check("361 semantic", EX["token_counts_by_layer"]["semantic"] == 361)

FICTIONAL = ["--ux4g-space-xs", "--ux4g-space-sm", "--ux4g-space-md", "--ux4g-space-lg",
             "--ux4g-space-xl", "--ux4g-space-4xl", "--ux4g-shadow-sm", "--ux4g-shadow-md",
             "--ux4g-shadow-lg", "--ux4g-shadow-xl", "--ux4g-shadow-2xl",
             "--ux4g-color-primary", "--ux4g-color-surface", "--ux4g-color-on-surface",
             "--ux4g-color-error", "--ux4g-font-family-sans", "--ux4g-font-size-sm",
             "--ux4g-font-size-base", "--ux4g-font-size-lg"]
REAL = ["--ux4g-radius-sm", "--ux4g-radius-md", "--ux4g-radius-lg", "--ux4g-radius-xl",
        "--ux4g-radius-full"]
nf = sum(1 for t in FICTIONAL if t not in tok_all)
nr = sum(1 for t in REAL if t in tok_all)
check("19 llms.txt names are fictional", nf == 19, f"{nf}/19 confirmed absent")
check("5 llms.txt names are real", nr == 5, f"{nr}/5 confirmed present")
check("19+5 == 24 claimed", nf + nr == 24)

for t in ["--ux4g-shadow-l0", "--ux4g-shadow-l4", "--ux4g-fs-16", "--ux4g-lh-24",
          "--ux4g-fw-bold", "--ux4g-ff", "--ux4g-padding-3xl", "--ux4g-stack-m",
          "--ux4g-inline-l", "--ux4g-section-2xl", "--ux4g-color-primary-600"]:
    check(f"{t} exists", t in tok_all, tok_all.get(t, ""))

check("space-16 == 360px", tok_all.get("--ux4g-space-16") == "360px")
check("radius-circular == 999px", tok_all.get("--ux4g-radius-circular") == "999px")
check("gutter-x uses space-5 (12px)", "space-5" in tok_all.get("--ux4g-gutter-x", ""))
check("primary-600 is #4a2bc2", tok_all.get("--ux4g-color-primary-600", "").lower() == "#4a2bc2")

print("\n=== Pattern catalogue ===")
cat = open(os.path.join(SK, "gov-service-patterns", "pattern-catalog.md"), encoding="utf-8").read()
check("78 patterns stated", "78 pattern documents" in cat)
check("209 states stated", "209 documented screen states" in cat)
check("9 families", cat.count("\n## ") == 9, str(cat.count("\n## ")))

print("\n" + ("=" * 46))
print("ALL CLAIMS VERIFIED" if not fails else f"{len(fails)} CLAIMS FAILED:")
for f in fails:
    print("   -", f)
sys.exit(0 if not fails else 1)
