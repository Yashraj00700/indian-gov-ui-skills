#!/usr/bin/env python3
"""Recursively follow @import chains of a CSS entry point and save the whole tree."""
import os, re, sys, json, time
from urllib.parse import urljoin, urlparse, unquote
from urllib.request import Request, urlopen

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"
IMP = re.compile(r"""@import\s+(?:url\(\s*)?['"]([^'"]+)['"]""", re.I)
URLF = re.compile(r"""url\(\s*['"]?(?!data:)([^'")]+)['"]?\s*\)""", re.I)


def fetch(u):
    with urlopen(Request(u, headers={"User-Agent": UA}), timeout=60) as r:
        return r.read()


def save(u, body, out):
    p = urlparse(u)
    parts = [x for x in unquote(p.path).split("/") if x not in ("", ".", "..")]
    fp = os.path.join(out, p.netloc, *parts)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "wb").write(body)
    return fp


def run(entry, out):
    q, seen, saved, failed = [entry], set(), {}, {}
    while q:
        u = q.pop(0)
        if u in seen:
            continue
        seen.add(u)
        try:
            body = fetch(u)
        except Exception as e:
            failed[u] = f"{type(e).__name__}: {e}"[:120]
            continue
        save(u, body, out)
        saved[u] = len(body)
        time.sleep(0.06)
        if not u.lower().split("?")[0].endswith(".css"):
            continue
        txt = body.decode("utf-8", "ignore")
        for m in IMP.findall(txt) + URLF.findall(txt):
            nu = urljoin(u, m.strip()).split("#")[0]
            if urlparse(nu).netloc == urlparse(entry).netloc and nu not in seen:
                q.append(nu)
    return saved, failed


if __name__ == "__main__":
    entry, out = sys.argv[1], sys.argv[2]
    s, f = run(entry, out)
    json.dump({"saved": s, "failed": f}, open(os.path.join(out, "_css_manifest.json"), "w"), indent=1)
    print(json.dumps({"files": len(s), "bytes": sum(s.values()), "failed": len(f)}, indent=1))
    for k in list(f)[:8]:
        print("FAIL", k, f[k])
