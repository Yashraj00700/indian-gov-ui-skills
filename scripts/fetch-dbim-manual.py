#!/usr/bin/env python3
"""
Fetch the Digital Brand Identity Manual v3 text from the official MeitY flipbook.

The manual is a Government of India publication and is NOT redistributed in this
repository. This script reconstructs the full text locally, from source, so the
`dbim-brand-identity` skill can grep it.

Output: skills/dbim-brand-identity/dbim-v3-manual-full-text.txt

Usage:
    python3 scripts/fetch-dbim-manual.py
"""
import json
import os
import re
import sys
from urllib.request import Request, urlopen

SRC = ("https://dbimtoolkit.digifootprint.gov.in/dbim-flipbook"
       "/files/search/book_config.js")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "skills", "dbim-brand-identity",
                   "dbim-v3-manual-full-text.txt")

HEADER = """Digital Brand Identity Manual, Version 3 (January 2025)
Digital Governance Division, Ministry of Electronics and Information Technology,
Government of India.

Source: https://dbimtoolkit.digifootprint.gov.in/dbim-flipbook/index.html (flipbook text layer)
Retrieved locally by scripts/fetch-dbim-manual.py — not redistributed with this repo.
This is Government of India material, reproduced here for reference only.
"""


def main():
    print(f"Fetching {SRC}")
    try:
        req = Request(SRC, headers={"User-Agent": UA})
        with urlopen(req, timeout=90) as r:
            raw = r.read().decode("utf-8", "ignore")
    except Exception as e:
        sys.exit(f"ERROR: could not fetch the flipbook source: {e}\n"
                 f"The manual is also readable at "
                 f"https://dbimtoolkit.digifootprint.gov.in/dbim-flipbook/index.html")

    m = re.search(r"var\s+textForPages\s*=\s*(\[.*\])\s*;?\s*$", raw, re.S)
    if not m:
        sys.exit("ERROR: could not locate textForPages[] — the flipbook format "
                 "may have changed. Please open an issue.")

    pages = json.loads(m.group(1))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)

    written = 0
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(HEADER)
        for i, page in enumerate(pages, 1):
            s = (page.replace("\r\n", "\n").replace("\r", "\n")
                     .replace("\x0b", "\n").replace("\x0c", "\n"))
            s = re.sub(r"[ \t]+", " ", s)
            s = re.sub(r"\n{3,}", "\n\n", s).strip()
            if s:
                fh.write(f"\n\n===== PAGE {i} =====\n{s}")
                written += 1

    size = os.path.getsize(OUT)
    print(f"OK  {len(pages)} pages ({written} with text) -> {OUT}")
    print(f"    {size:,} bytes")
    if written < 100:
        print("WARNING: fewer pages than expected — verify the output.")


if __name__ == "__main__":
    main()
