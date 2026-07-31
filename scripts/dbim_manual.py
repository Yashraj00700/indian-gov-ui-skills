#!/usr/bin/env python3
"""Extract the full Digital Brand Identity Manual text from the flipbook's book_config.js."""
import re, json, os

SRC = "dbim-manual/book_config.js"
OUT = "dbim-manual"

t = open(SRC, encoding="utf-8", errors="ignore").read()
m = re.search(r"var\s+textForPages\s*=\s*(\[.*\])\s*;?\s*$", t, re.S)
arr = json.loads(m.group(1))

clean = []
for i, p in enumerate(arr, 1):
    s = p.replace("\r\n", "\n").replace("\r", "\n").replace("\x0b", "\n").replace("\x0c", "\n")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s).strip()
    clean.append({"page": i, "text": s, "chars": len(s)})

json.dump(clean, open(os.path.join(OUT, "pages.json"), "w"), indent=1, ensure_ascii=False)
with open(os.path.join(OUT, "DBIM-v3-full-text.txt"), "w", encoding="utf-8") as f:
    f.write("Digital Brand Identity Manual, Version 3 (January 2025)\n"
            "Digital Governance Division, Ministry of Electronics and Information Technology,\n"
            "Government of India.\n"
            "Source: https://dbimtoolkit.digifootprint.gov.in/dbim-flipbook/index.html (flipbook text layer)\n")
    for c in clean:
        if c["chars"]:
            f.write(f"\n\n===== PAGE {c['page']} =====\n{c['text']}")

tot = sum(c["chars"] for c in clean)
print(f"PAGES              : {len(clean)}")
print(f"non-empty pages    : {sum(1 for c in clean if c['chars'] > 0)}")
print(f"TOTAL CHARS        : {tot:,}")
print("\n=== longest pages ===")
for c in sorted(clean, key=lambda x: -x["chars"])[:10]:
    head = c["text"].split("\n")[0][:70]
    print(f"  p{c['page']:>3}  {c['chars']:>5}  {head}")
