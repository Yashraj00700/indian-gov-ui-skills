#!/usr/bin/env python3
"""Build a pattern catalogue: family -> pattern -> variants + documented states."""
import os, re, json, collections

SRC = "docsite/doc.ux4g.gov.in/web/llms/patterns"
FAMILIES = {
    "identity-access": "Identity & Access",
    "consent-declaration": "Consent & Declaration",
    "application-submission": "Application & Submission",
    "status-tracker": "Status & Tracking",
    "payment-transactions": "Payment & Transactions",
    "search-discovery": "Search & Discovery",
    "dashboard": "Dashboard & My Applications",
    "notifications": "Notifications",
    "feedback-communication": "Feedback & Communication",
}

cat = collections.OrderedDict((v, []) for v in FAMILIES.values())
tot_states = 0

for fn in sorted(os.listdir(SRC)):
    if not fn.endswith(".md"):
        continue
    fam = next((v for k, v in FAMILIES.items() if fn.startswith(k)), None)
    if not fam:
        continue
    t = open(os.path.join(SRC, fn), encoding="utf-8", errors="ignore").read()
    m = re.search(r"^# (.+)$", t, re.M)
    title = m.group(1).strip() if m else fn
    desc = ""
    dm = re.search(r"^# .+\n\n(.+?)\n", t, re.M)
    if dm:
        desc = dm.group(1).strip()
    variants = re.findall(r"^- ([A-Za-z][^:]{0,40}): https", t, re.M)
    states = re.findall(r"^### \d+\. (.+)$", t, re.M)
    # normalise "Card — OTP Entry - Active Timer" -> "OTP Entry - Active Timer"
    norm, seen = [], set()
    for s in states:
        s2 = re.sub(r"^[A-Za-z ]+ — ", "", s).strip()
        if s2 not in seen:
            seen.add(s2)
            norm.append(s2)
    tot_states += len(norm)
    cat[fam].append({"file": fn, "title": title, "desc": desc,
                     "variants": variants, "states": norm,
                     "bytes": os.path.getsize(os.path.join(SRC, fn))})

lines = ["# UX4G government service pattern catalogue", "",
         "Extracted from `doc.ux4g.gov.in/web/llms/patterns/` (78 pattern documents) on 30 Jul 2026.",
         "",
         f"**9 families · {sum(len(v) for v in cat.values())} patterns · "
         f"{tot_states} documented screen states.**", "",
         "Each source document also carries full HTML, React JSX and Angular template markup",
         "for every state. Fetch the document when you need the markup:", "",
         "```",
         "https://doc.ux4g.gov.in/web/llms/patterns/<file>",
         "```", ""]

for fam, items in cat.items():
    if not items:
        continue
    lines += [f"## {fam}", "", f"{len(items)} patterns", ""]
    for it in sorted(items, key=lambda x: -len(x["states"])):
        lines.append(f"### {it['title']}")
        lines.append("")
        if it["desc"]:
            lines.append(it["desc"])
            lines.append("")
        lines.append(f"`{it['file']}` · {it['bytes']//1024} KB")
        if it["variants"]:
            lines.append(f"· layouts: {', '.join(it['variants'])}")
        lines.append("")
        if it["states"]:
            lines.append(f"**{len(it['states'])} documented states:**")
            lines.append("")
            for s in it["states"]:
                lines.append(f"- {s}")
            lines.append("")

open("refs/gov-pattern-catalog.md", "w").write("\n".join(lines))
print(f"patterns: {sum(len(v) for v in cat.values())}  states: {tot_states}")
print(f"catalog chars: {len(chr(10).join(lines)):,}")
for fam, items in cat.items():
    st = sum(len(i['states']) for i in items)
    print(f"  {fam:32s} {len(items):>2} patterns  {st:>3} states")
