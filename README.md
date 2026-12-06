<div align="center">

![Indian Gov UI Skills — AI agent skills for building accessible Indian government websites with UX4G, DBIM, GIGW and WCAG](assets/banner.svg)

**AI agent skills for building Indian government websites — UX4G, DBIM, GIGW and WCAG, extracted from source and verified in CI.**

Works with Claude Code, OpenAI Codex, Cursor, Gemini CLI, GitHub Copilot CLI, Windsurf, Cline, Continue — anything that can read a Markdown file.

[![verify](https://github.com/Yashraj00700/indian-gov-ui-skills/actions/workflows/verify.yml/badge.svg)](https://github.com/Yashraj00700/indian-gov-ui-skills/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-4a2bc2.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-4-4a2bc2)](skills/)
[![Claims verified](https://img.shields.io/badge/claims%20verified-60-0a7c5a)](scripts/audit.py)
[![UX4G](https://img.shields.io/badge/UX4G-3.0.18-ff7700)](https://ux4g.gov.in)
[![DBIM](https://img.shields.io/badge/DBIM-v3-1f5fbf)](https://dbimtoolkit.digifootprint.gov.in)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-0a7c5a.svg)](CONTRIBUTING.md)

[Install](#install) · [What's inside](#the-four-skills) · [Why it exists](#why-this-exists) · [Compatibility](#agent-compatibility) · [Contributing](CONTRIBUTING.md)

Built by [Raj Bhadane](https://commitment.live/raj-bhadane) at [Indigen Services](https://indigenservices.com), Nashik.

</div>

---

## Why this exists

Ask any AI coding agent to build an Indian government portal and it will confidently produce
something wrong. Not obviously wrong — *plausibly* wrong. It will cite GIGW for rules GIGW
doesn't contain, use CSS variables that don't exist, and pick a black body text colour that
the Government of India's brand manual explicitly forbids.

That's not the model being careless. It's that the source material is scattered across a
177-page PDF flipbook, a 145-file CSS tree, a Storybook, and three overlapping standards
that most people can't name the boundaries of.

**So this repo went and read all of it.** 997 files, 81 MB, downloaded from the official
sources, mechanically extracted, and compressed into four skills your agent loads on demand.

![Where every number comes from: mirror the source, extract mechanically, write the skills, re-verify in CI](assets/pipeline.svg)

### The finding that started it

While extracting the UX4G token API, one thing stood out:

![19 of 24 CSS token names in UX4G's official AI documentation do not exist in the shipped CSS](assets/token-trap.svg)

UX4G publishes an `llms-full.txt` specifically so AI agents can consume its design system.
**19 of the 24 token names in it do not exist in the shipped CSS.** An agent that trusts the
official AI documentation writes `padding: var(--ux4g-space-md)` — which resolves to nothing,
silently, with no error anywhere.

That's the whole thesis. Documentation drifts from implementation, agents can't tell, and
the failure is invisible. Reference data has to be *extracted*, not *recalled*.

---

## Install

**One command, if you use Claude Code:**

```bash
git clone https://github.com/Yashraj00700/indian-gov-ui-skills && cd indian-gov-ui-skills && ./install.sh claude
```

<details>
<summary><b>Other targets</b></summary>

```bash
./install.sh                  # interactive picker
./install.sh claude           # Claude Code, all projects  → ~/.claude/skills
./install.sh claude-project   # Claude Code, this project  → ./.claude/skills
./install.sh cursor           # Cursor rules               → ./.cursor/rules
./install.sh copy <dir>       # plain copy anywhere
```

</details>

Then just work normally. Ask *"build the header for a ministry site"* and the relevant skill
loads itself.

**Optional** — pull the DBIM manual text so your agent can grep all 177 pages:

```bash
python3 scripts/fetch-dbim-manual.py
```

> The manual is Government of India material with no reproduction grant, so it is fetched
> locally and never committed here. See [NOTICE](NOTICE).

---

## The four skills

![Four skills and how an agent routes between them](assets/skill-map.svg)

### 🏛️ `indian-gov-web-ui` — start here

The umbrella. **What must be on the page, and what will actually get you fined.**

- GIGW 3.0 requirements, clause by clause, with verbatim quotes
- The WCAG success criteria that carry legal weight in India, and why
- Devanagari typesetting — line height, grapheme-cluster counting, `lang` attributes
- Admin panel patterns (SC 3.3.4 applies to staff tools too — no exemption)

<details>
<summary>Things it corrects</summary>

- **GIGW 3.0 does not require breadcrumbs.** Zero occurrences in the official PDF. It requires a link to the homepage and to the parent section. Breadcrumbs satisfy that; they aren't mandated.
- **GIGW does not mandate the `अ- अ अ+` toolbar.** What's mandated is WCAG 1.4.4 resize-to-200%. The widget is a convention, not a rule.
- **An admin panel is not exempt from WCAG.** SC 3.3.4 targets data-editing UIs specifically.

</details>

### 🎨 `dbim-brand-identity`

**The Government of India's visual identity**, from the Digital Brand Identity Manual v3
(January 2025, MeitY Digital Governance Division).

- The functional colour palette, with every hex from Table 1
- Noto Sans type scale — desktop and mobile, both mandatory
- The four State Emblem logo lockups, and how authorization decides which you use
- Header and footer anatomy; imagery specs; banner dimensions
- An 80-item compliance checklist, restructured for actual review use

<details>
<summary>Things it corrects</summary>

- **Body text is `#150202` (Deep Earthy Brown), not black.** Pure black is reserved for the State Emblem on light backgrounds.
- **DBIM's line-height floor conflicts with WCAG.** The manual says 1.2–1.5×; WCAG 1.4.12 needs text readable at 1.5×, and Devanagari needs 1.7+. Implementing 1.2 literally ships a violation.
- **DBIM is Government-of-India-scoped.** A *state* corporation isn't bound by it. Following it is defensible; calling it mandatory is wrong.
- **The footer background must be the key colour** of your chosen palette group. Most sites miss this.

</details>

### ⚙️ `ux4g-design-system`

**UX4G 3.0.18**, extracted from the shipped CSS — 870 tokens, 2,669 classes, 52 components.

- The real token API, including the inline/stack/section spacing model
- Per-component class inventory, safe to use directly
- Install paths for CDN, npm, Angular and Flutter
- The interop hazards, with file and line numbers

<details>
<summary>Things it corrects</summary>

- **19 of 24 tokens in UX4G's own `llms-full.txt` don't exist.** See above.
- **`components/button.css:46` contains a bare, unscoped `:focus {}`** that restyles focus on every focusable element on the page — including your components.
- **npm `ux4g-web-components@1.0.2` ships v3.** That's a *packaging* version. Its CSS is one 8,000,505-byte file.
- **There is no official React package.** `ux4g-react`, `@hopline/ux4g-react` and `ux4g-ui` are unaffiliated third parties.
- **v2.0.8 is still live on the CDN** and is a Bootstrap fork with unprefixed classes that will collide. Establish which version someone means.

</details>

### 🧭 `gov-service-patterns`

**78 citizen-service patterns across 209 documented screen states** — the part that matters
most, because in a government service the citizen usually has no alternative provider.

| Family | Patterns | States |
|---|---|---|
| Identity & Access | 9 | 61 |
| Feedback & Communication | 25 | 58 |
| Application & Submission | 6 | 35 |
| Consent & Declaration | 6 | 13 |
| Search & Discovery | 12 | 12 |
| Payment & Transactions | 7 | 8 |
| Notifications | 4 | 12 |
| Dashboard & My Applications | 5 | 6 |
| Status & Tracking | 4 | 4 |

<details>
<summary>The states teams forget</summary>

- **"Incorrect OTP (attempt 1)" and "(last attempt)" are different screens.** Tell people how many tries remain *before* the last one.
- **Session expiry is three states**, not one: warning → critical → ended.
- **Payment redirect and payment failure are first-class states.** Money ambiguity is the worst outcome in government UX.
- **Consent needs history and withdrawal**, or it isn't consent — and that's where DPDP Act expectations land.
- **Save & resume** exists because government forms are long and sessions die. Losing a half-filled form costs a citizen a day.

</details>

---

## Agent compatibility

These are plain Markdown files with YAML frontmatter. Nothing is Claude-specific except the
loading convention.

| Agent | How | Auto-loads? |
|---|---|---|
| **Claude Code** | `./install.sh claude` | ✅ native skills |
| **Cursor** | `./install.sh cursor` | ✅ as rules |
| **OpenAI Codex** | Clone the repo; [`AGENTS.md`](AGENTS.md) tells it how to route | ✅ via AGENTS.md |
| **Gemini CLI** | Point `GEMINI.md` at `skills/`, or paste a `SKILL.md` | ⚠️ manual |
| **GitHub Copilot CLI** | `./install.sh copy .github/skills` | ⚠️ manual |
| **Windsurf / Cline / Continue** | `./install.sh copy <rules dir>` | ⚠️ manual |
| **Anything else** | `@`-mention or paste the relevant `SKILL.md` | ⚠️ manual |

> **Honest caveat:** only Claude Code and Cursor have a real auto-discovery convention today.
> Everywhere else, "installing" means putting the files where your agent looks, or pointing
> at them. The content works identically — [`AGENTS.md`](AGENTS.md) is written so any agent
> can self-route.

---

## What's in the box

```
skills/
├── indian-gov-web-ui/        GIGW 3.0 · WCAG in India · Devanagari · admin panels
│   ├── SKILL.md
│   ├── gigw-requirements.md      clause-by-clause, verbatim quotes
│   ├── dbim-visual-spec.md
│   └── admin-patterns.md
├── dbim-brand-identity/      colours · type · emblem · header/footer · compliance
│   ├── SKILL.md
│   └── compliance-matrix.md      46 generic + 34 ministry checks, each cited
├── ux4g-design-system/       tokens · components · install · interop hazards
│   ├── SKILL.md
│   ├── tokens.md                 all 870 tokens by layer, with values
│   ├── components.md             52 components, every class in each
│   └── patterns-utilities.md
└── gov-service-patterns/     78 patterns · 209 screen states
    ├── SKILL.md
    └── pattern-catalog.md

data/ux4g-3.0.18-extract.json    machine-readable: every token, class and component
scripts/                          the extraction and verification pipeline
```

**Bonus:** [`data/ux4g-3.0.18-extract.json`](data/ux4g-3.0.18-extract.json) is a complete
machine-readable dump of the UX4G 3.0.18 token and class inventory. Useful on its own —
build a theme generator, a linter, a Figma plugin.

---

## Verification

Every factual claim is asserted against its source, and CI runs the checks on every push
plus weekly against live upstreams.

```bash
python3 scripts/validate.py   # skill frontmatter + reference-file integrity
python3 scripts/audit.py      # 60 assertions: every hex, dimension, count, token
```

```
=== DBIM claims vs manual text ===
  ✓ Deep Earthy Brown #150202          ✓ icon sizes 24/32/48/64
  ✓ Noto Sans mandatory                ✓ banner 1800x338/500/600
  ...
=== UX4G claims vs shipped CSS ===
  ✓ 52 components — 52                 ✓ 870 tokens — 870
  ✓ 19 llms.txt names are fictional — 19/19 confirmed absent
  ...
ALL CLAIMS VERIFIED
```

If upstream changes and a claim goes stale, **CI goes red**. That's the point.

---

## What this is not

- **Not official.** Community project. Not affiliated with or endorsed by MeitY, NeGD, NIC
  or DIC.
- **Not a compliance certificate.** These skills encode requirements; they don't audit
  anything. UX4G's own FAQ is explicit that using the design system doesn't confer WCAG or
  GIGW compliance. You still need a real accessibility audit.
- **Not legal advice.** Obligations arise from the RPwD Act 2016, GIGW and related
  instruments. Verify against primary sources.
- **Not a redistribution of government material.** The DBIM manual is fetched locally, never
  committed. No emblems, flags or department logos are included. See [NOTICE](NOTICE).

---

## Known gaps

Stated plainly, because a confident guess is worse than an admitted gap:

- **DBIM primary palette group names and hex values.** Published as an image; the
  authoritative picker sits behind a government SSO login. The skills say so instead of
  guessing. [Help wanted.](CONTRIBUTING.md)
- **The DBIM Toolkit's icon, banner and persona libraries** need the same login.
- **State-level obligations** are thinner than central ones. DBIM is GoI-scoped and what
  binds state portals is genuinely less clear.

---

## Contributing

Corrections with a source URL are the most valuable thing you can send.
See [CONTRIBUTING.md](CONTRIBUTING.md) — the one rule is that every claim needs an assertion
in `scripts/audit.py`.

---

## Acknowledgements

Built on the work of the teams behind **UX4G** (NeGD / DIC, MeitY), the **Digital Brand
Identity Manual** (Digital Governance Division, MeitY, with NIC's Web Technology Division),
and **GIGW** — and on UX4G's decision to publish its design system under the MIT License,
which made a lot of this possible.

<div align="center">

**If this saved you a day of reading PDFs, a ⭐ helps others find it.**

<sub>

`ux4g` · `dbim` · `gigw` · `wcag` · `indian government website` · `gov.in` · `design system` ·
`accessibility` · `claude skills` · `ai agent skills` · `agent skills` · `codex` · `cursor rules` ·
`digital india` · `meity` · `negd` · `nic` · `aadhaar ui` · `devanagari` · `government design system india`

</sub>

</div>
