#!/usr/bin/env python3
"""Extract readable text + headings from mirrored prerendered HTML into .txt files."""
import os, re, sys, html, json

BLOCK = re.compile(r"(?is)</(p|div|section|li|tr|h[1-6]|td|th|article|header|footer|nav|main|figcaption|dt|dd|blockquote|pre)>")


def visible(t):
    t = re.sub(r"(?is)<(script|style|noscript|svg|template)\b.*?</\1>", " ", t)
    t = BLOCK.sub("\n", t)
    t = re.sub(r"(?i)<br\s*/?>", "\n", t)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    t = html.unescape(t)
    lines = [re.sub(r"[ \t ]+", " ", l).strip() for l in t.split("\n")]
    out, prev = [], None
    for l in lines:
        if l and l != prev:
            out.append(l)
            prev = l
    return "\n".join(out)


def headings(t):
    hs = []
    for m in re.finditer(r"(?is)<h([1-6])[^>]*>(.*?)</h\1>", t):
        txt = html.unescape(re.sub(r"(?s)<[^>]+>", " ", m.group(2)))
        txt = re.sub(r"\s+", " ", txt).strip()
        if txt:
            hs.append((int(m.group(1)), txt))
    return hs


def title(t):
    m = re.search(r"(?is)<title[^>]*>(.*?)</title>", t)
    return re.sub(r"\s+", " ", html.unescape(m.group(1))).strip() if m else ""


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    idx = []
    for dp, _, fns in os.walk(src):
        for fn in fns:
            if not fn.endswith((".html", ".htm")):
                continue
            fp = os.path.join(dp, fn)
            raw = open(fp, encoding="utf-8", errors="ignore").read()
            v = visible(raw)
            rel = os.path.relpath(fp, src).replace(os.sep, "__")
            op = os.path.join(dst, rel.rsplit(".", 1)[0] + ".txt")
            open(op, "w", encoding="utf-8").write(v)
            idx.append({"src": os.path.relpath(fp, src), "txt": os.path.basename(op),
                        "title": title(raw), "chars": len(v),
                        "headings": [f"h{a}:{b}" for a, b in headings(raw)][:60]})
    idx.sort(key=lambda x: -x["chars"])
    json.dump(idx, open(os.path.join(dst, "_index.json"), "w"), indent=1)
    print(f"pages: {len(idx)}  total chars: {sum(i['chars'] for i in idx):,}")
    print("\n=== richest pages ===")
    for i in idx[:18]:
        print(f"  {i['chars']:>7,}  {i['src']}")
