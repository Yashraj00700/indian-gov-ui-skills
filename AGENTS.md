# AGENTS.md

Instructions for AI coding agents working in this repository, and for agents that have
loaded these skills into another project.

## What this repository is

Four **agent skills** for building Indian government websites correctly. Each skill is a
plain Markdown file with YAML frontmatter, plus reference files. No runtime, no
dependencies, no build step.

```
skills/
  indian-gov-web-ui/      GIGW 3.0, WCAG legal exposure in India, Devanagari  ← start here
  dbim-brand-identity/    Government of India visual identity (DBIM v3)
  ux4g-design-system/     UX4G 3.0.18 tokens, components, install, hazards
  gov-service-patterns/   78 citizen-service flows, 209 screen states
```

## Routing

Pick the skill by what the question is really about:

| The question is about | Load |
|---|---|
| What must be on the page; is this legally required; Hindi/Marathi/regional text | `indian-gov-web-ui` |
| Colours, fonts, emblem, logo lockup, header/footer, brand compliance | `dbim-brand-identity` |
| Writing the CSS/HTML; token names; component classes; installing UX4G | `ux4g-design-system` |
| A citizen journey: sign-in, OTP, application, payment, tracking, grievance | `gov-service-patterns` |

Load more than one when the task spans them. A homepage build typically needs all four.

## Rules when using these skills

1. **Do not invent `--ux4g-*` token names.** UX4G's own published AI documentation lists 19
   token names that do not exist in the shipped CSS, and CSS custom properties fail
   silently. Use `skills/ux4g-design-system/tokens.md` as the only source of token names.
   If a name is not in that file, it does not exist.

2. **Do not state DBIM primary-palette hex values.** The palette is published as an image;
   the authoritative list is behind a government SSO login. Say so rather than guessing.

3. **Do not claim a site is compliant.** These skills encode requirements; they do not
   perform a conformance audit. UX4G's own FAQ is explicit that using the design system
   does not confer WCAG or GIGW compliance.

4. **Never reproduce the State Emblem, the National Flag, or department logos.** They are
   excluded from every licence involved here, and their use is governed by the State Emblem
   of India (Regulation of Use) Rules, 2007.

5. **Prefer the reference file over recall.** Each skill ships machine-extracted tables.
   Grep them. If the answer is not there, say the source needs checking rather than
   producing a plausible value.

## Contributing changes to this repository

Every factual claim in the skills is checked against source. Before opening a PR:

```bash
python3 scripts/validate.py    # frontmatter + reference-file integrity
python3 scripts/audit.py       # 60 factual assertions against source
```

Both must pass. CI runs them on every push.

If you change a number, a hex value, a token name or a dimension, **add or update the
corresponding assertion in `scripts/audit.py`.** A claim in a skill that no assertion
covers is a claim nobody is checking.

To work with the DBIM manual text (not committed — Government of India material):

```bash
python3 scripts/fetch-dbim-manual.py
```

## House style for the skills

- Lead with what people get wrong, not with a feature tour.
- Every number traceable to a source; date-stamp anything extracted.
- Flag conflicts between standards rather than silently picking one — for example DBIM's
  1.2× line-height floor against WCAG's 1.5×.
- Say plainly when something is unknown or gated. "Behind SSO" is a useful answer;
  a plausible guess is not.
