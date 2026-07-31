# Contributing

Corrections are the most valuable contribution here. These skills exist to stop agents
repeating plausible-but-wrong facts, so a single verified correction beats a lot of prose.

## The one rule

**Every factual claim must be traceable to a primary source, and covered by an assertion.**

If you add or change a number, hex value, token name, dimension, clause reference or
requirement, add the matching check to `scripts/audit.py`. A claim no assertion covers is a
claim nobody is checking, and it will rot.

## Before opening a PR

```bash
python3 scripts/fetch-dbim-manual.py   # one-time: pulls the DBIM text locally
python3 scripts/validate.py            # skill frontmatter + reference-file integrity
python3 scripts/audit.py               # all factual assertions
```

Both scripts must exit 0. CI runs them on every push and weekly against live sources.

## Especially wanted

- **Upstream drift.** UX4G ships new versions. If `cdn.ux4g.gov.in` moves past 3.0.18, the
  token and class inventories need regenerating — see below.
- **Corrections with evidence.** If something here is wrong, open an issue with the source
  URL and the specific text. "This contradicts §4.3 of the manual" is ideal.
- **The DBIM primary palette.** The colour groups are published as an image, and the
  authoritative picker is behind a government SSO login. If you have legitimate access and
  can confirm the group names and hex values from an official source, that would close the
  single biggest gap in `dbim-brand-identity`.
- **State-level guidance.** DBIM is Government-of-India-scoped. Real, cited guidance on
  what binds state portals and corporations would be genuinely useful.
- **Other agent formats.** Installer support for more agents is welcome, provided it is
  honest about what does and does not carry across (see the Cursor caveat in `install.sh`).

## Regenerating the UX4G inventory for a new version

```bash
# 1. mirror the CSS tree for the new version
python3 scripts/css_tree.py "https://cdn.ux4g.gov.in/UX4G@<VERSION>/index.css" ./_cdn

# 2. re-extract tokens and classes
python3 scripts/extract.py _cdn/cdn.ux4g.gov.in/UX4G@<VERSION>

# 3. regenerate the reference tables
python3 scripts/build_refs.py

# 4. re-run the checks and update any assertion whose value legitimately changed
python3 scripts/audit.py
```

Then update the version string in `skills/ux4g-design-system/SKILL.md`, and say in the PR
what changed between versions — that diff is useful to readers.

## What does not belong here

- **Government of India manual text.** The DBIM manual is fetched at runtime, never
  committed. CI fails the build if it appears in the tree.
- **Emblems, flags, department logos.** Excluded from every licence involved, and their use
  is governed by the State Emblem of India (Regulation of Use) Rules, 2007.
- **Claims of compliance.** These skills encode requirements. They do not audit anything,
  and the README should never suggest otherwise.
- **Unsourced best practice.** Plenty of good advice exists elsewhere. This repo's value is
  that its claims are checked.

## Style

- Lead with what people get wrong.
- Date-stamp extracted values.
- Surface conflicts between standards instead of quietly picking a side.
- When something is unknown or access-gated, say so. That is a useful answer.

## Licence

Contributions are accepted under the MIT License (see `LICENSE`). Do not contribute
material you do not have the right to license this way — see `NOTICE` for how upstream
sources are handled.
