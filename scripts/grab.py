#!/usr/bin/env python3
"""Robust bulk downloader: URL-quotes paths, saves everything, reports."""
import os, sys, json, time, hashlib
from urllib.parse import urlparse, urlunparse, quote, unquote
from urllib.request import Request, urlopen

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")


def norm(url):
    p = urlparse(url)
    return urlunparse(p._replace(path=quote(unquote(p.path), safe="/%:@&=+$,~"),
                                 fragment=""))


def dest(url, out):
    p = urlparse(url)
    path = unquote(p.path)
    if path.endswith("/") or not path:
        path += "index.html"
    if p.query:
        stem, ext = os.path.splitext(path)
        path = f"{stem}__q{hashlib.md5(p.query.encode()).hexdigest()[:8]}{ext or '.html'}"
    if not os.path.splitext(path)[1]:
        path += ".html"
    parts = [x for x in path.split("/") if x not in ("", ".", "..")]
    return os.path.join(out, p.netloc, *parts)


def get(urls, out, delay=0.12):
    ok, bad = {}, {}
    for i, u in enumerate(sorted(set(urls)), 1):
        try:
            req = Request(norm(u), headers={"User-Agent": UA, "Accept": "*/*"})
            with urlopen(req, timeout=60) as r:
                body = r.read()
                ctype = r.headers.get("Content-Type", "")
            fp = dest(u, out)
            os.makedirs(os.path.dirname(fp), exist_ok=True)
            with open(fp, "wb") as fh:
                fh.write(body)
            ok[u] = {"path": os.path.relpath(fp, out), "bytes": len(body), "type": ctype}
        except Exception as e:
            bad[u] = f"{type(e).__name__}: {e}"[:160]
        if i % 20 == 0:
            print(f"  ...{i}/{len(set(urls))}", flush=True)
        time.sleep(delay)
    return ok, bad


if __name__ == "__main__":
    cfg = json.loads(sys.argv[1])
    urls = cfg["urls"]
    if cfg.get("url_file"):
        urls = urls + [l.strip() for l in open(cfg["url_file"]) if l.strip()]
    ok, bad = get(urls, cfg["out"])
    mf = os.path.join(cfg["out"], cfg.get("manifest", "_manifest.json"))
    os.makedirs(os.path.dirname(mf), exist_ok=True)
    with open(mf, "w") as fh:
        json.dump({"ok": ok, "failed": bad}, fh, indent=1)
    print(json.dumps({"downloaded": len(ok), "failed": len(bad),
                      "bytes": sum(v["bytes"] for v in ok.values())}, indent=1))
    for u, e in list(bad.items())[:10]:
        print("FAIL", u, e)
