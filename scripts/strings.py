#!/usr/bin/env python3
"""Pull human-readable string literals out of bundled JS chunks."""
import os, re, sys, json

LIT = re.compile(r'"((?:[^"\\]|\\.){4,400})"')
NOISE = re.compile(
    r"^(?:[a-zA-Z0-9_$\-\.\/]+|[\d\s\.,;:%#\-+*/()\[\]{}<>=|&!?~^`\'\"]+|"
    r"(?:[a-z]+-){1,}[a-z0-9]+|use [a-z]+|[A-Za-z]+\([^)]*\))$")
WORDS = re.compile(r"[A-Za-z]{2,}")


def looks_like_prose(s):
    if len(s) < 8 or len(s) > 400:
        return False
    if s.startswith(("http", "data:", "/_next", "@", "\\u", "0x")):
        return False
    if NOISE.match(s):
        return False
    w = WORDS.findall(s)
    if len(w) < 2:
        return False
    # ratio of letters+spaces to total
    good = sum(1 for c in s if c.isalpha() or c in " ,.'’:;()/-&%")
    if good / len(s) < 0.82:
        return False
    if re.search(r"(function|return|var |const |=>|\{\}|prototype|module\.|require\()", s):
        return False
    if s.count("\\") > 1:
        return False
    return True


def extract(fp):
    t = open(fp, encoding="utf-8", errors="ignore").read()
    out, seen = [], set()
    for m in LIT.finditer(t):
        s = m.group(1)
        try:
            s = s.encode().decode("unicode_escape")
        except Exception:
            pass
        s = s.strip()
        if s and s not in seen and looks_like_prose(s):
            seen.add(s)
            out.append(s)
    return out


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    summary = {}
    for dp, _, fns in os.walk(src):
        for fn in sorted(fns):
            if not fn.endswith(".js"):
                continue
            fp = os.path.join(dp, fn)
            if os.path.getsize(fp) > 3_000_000:
                continue
            got = extract(fp)
            if len(got) < 3:
                continue
            name = re.sub(r"-[0-9a-f]{8,}(?=\.js$)", "", fn).replace(".js", "")
            rel = os.path.relpath(dp, src).replace(os.sep, "__")
            key = f"{rel}__{name}".strip("_.")
            op = os.path.join(dst, key + ".txt")
            open(op, "w", encoding="utf-8").write("\n".join(got))
            summary[key] = len(got)
    json.dump(summary, open(os.path.join(dst, "_summary.json"), "w"), indent=1)
    for k, v in sorted(summary.items(), key=lambda x: -x[1])[:30]:
        print(f"  {v:>5}  {k}")
    print(f"\nfiles with prose: {len(summary)}  total strings: {sum(summary.values())}")
