#!/usr/bin/env python3
"""Small polite mirror: crawls same-host HTML, saves pages + referenced assets."""
import os, re, sys, time, json, hashlib
from urllib.parse import urljoin, urlparse, unquote
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")

ASSET_EXT = re.compile(
    r"\.(css|js|mjs|json|png|jpe?g|gif|svg|webp|avif|ico|woff2?|ttf|otf|eot|"
    r"pdf|zip|docx?|xlsx?|pptx?|mp4|webm|txt|xml)$", re.I)

HREF = re.compile(r"""(?:href|src|data-src)\s*=\s*["']([^"'>\s]+)["']""", re.I)
SRCSET = re.compile(r"""srcset\s*=\s*["']([^"']+)["']""", re.I)
CSSURL = re.compile(r"""url\(\s*['"]?([^'")]+)['"]?\s*\)""", re.I)
CSSIMP = re.compile(r"""@import\s+(?:url\()?['"]([^'"]+)['"]""", re.I)


class Mirror:
    def __init__(self, roots, outdir, extra_hosts=(), max_pages=400, delay=0.15):
        self.roots = list(roots)
        self.hosts = {urlparse(r).netloc for r in roots} | set(extra_hosts)
        self.out = outdir
        self.max_pages = max_pages
        self.delay = delay
        self.seen, self.saved, self.failed = set(), {}, {}
        self.pages_done = 0
        os.makedirs(outdir, exist_ok=True)

    def local_path(self, url):
        p = urlparse(url)
        path = unquote(p.path)
        if path.endswith("/") or path == "":
            path += "index.html"
        if p.query:
            stem, ext = os.path.splitext(path)
            h = hashlib.md5(p.query.encode()).hexdigest()[:8]
            path = f"{stem}__q{h}{ext or '.html'}"
        if not os.path.splitext(path)[1]:
            path += ".html"
        parts = [x for x in path.split("/") if x not in ("", ".", "..")]
        return os.path.join(self.out, p.netloc, *parts)

    def fetch(self, url):
        from urllib.parse import urlunparse, quote
        p = urlparse(url)
        url = urlunparse(p._replace(path=quote(unquote(p.path), safe="/%:@&=+$,~")))
        req = Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
        with urlopen(req, timeout=45) as r:
            return r.read(), r.headers.get("Content-Type", ""), r.geturl()

    def save(self, url, body):
        fp = self.local_path(url)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, "wb") as fh:
            fh.write(body)
        self.saved[url] = {"path": os.path.relpath(fp, self.out), "bytes": len(body)}
        return fp

    def candidates(self, base, text, is_css):
        out = set()
        if is_css:
            for m in list(CSSURL.findall(text)) + list(CSSIMP.findall(text)):
                out.add(m)
        else:
            out.update(HREF.findall(text))
            for ss in SRCSET.findall(text):
                for part in ss.split(","):
                    bit = part.strip().split(" ")[0]
                    if bit:
                        out.add(bit)
        res = []
        for c in out:
            c = c.strip()
            if not c or c.startswith(("data:", "mailto:", "tel:", "javascript:", "#")):
                continue
            u = urljoin(base, c)
            u, _, _ = u.partition("#")
            if urlparse(u).scheme in ("http", "https"):
                res.append(u)
        return res

    def run(self):
        queue = [(u, True) for u in self.roots]
        while queue:
            url, is_page = queue.pop(0)
            if url in self.seen:
                continue
            self.seen.add(url)
            host = urlparse(url).netloc
            if host not in self.hosts:
                continue
            if is_page and self.pages_done >= self.max_pages:
                continue
            try:
                body, ctype, final = self.fetch(url)
            except (HTTPError, URLError, OSError) as e:
                self.failed[url] = str(e)[:140]
                continue
            self.save(url, body)
            time.sleep(self.delay)
            is_html = "html" in ctype.lower()
            is_css = "css" in ctype.lower() or url.lower().endswith(".css")
            if is_html:
                self.pages_done += 1
            if not (is_html or is_css):
                continue
            try:
                text = body.decode("utf-8", "ignore")
            except Exception:
                continue
            for u in self.candidates(final, text, is_css):
                if u in self.seen:
                    continue
                if urlparse(u).netloc not in self.hosts:
                    continue
                asset = bool(ASSET_EXT.search(urlparse(u).path))
                queue.append((u, not asset))
        return self


if __name__ == "__main__":
    cfg = json.loads(sys.argv[1])
    m = Mirror(cfg["roots"], cfg["out"], cfg.get("extra_hosts", []),
               cfg.get("max_pages", 400)).run()
    report = {"saved": len(m.saved), "failed": len(m.failed),
              "bytes": sum(v["bytes"] for v in m.saved.values()),
              "pages": m.pages_done}
    with open(os.path.join(cfg["out"], "_manifest.json"), "w") as fh:
        json.dump({"report": report, "saved": m.saved, "failed": m.failed}, fh, indent=1)
    print(json.dumps(report, indent=1))
