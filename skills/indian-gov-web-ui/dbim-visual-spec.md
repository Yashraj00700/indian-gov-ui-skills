# DBIM v3.0 — visual specification

Digital Brand Identity Manual, Version 3.0. Read from the official 177-page PDF on the
DBIM Toolkit (`dbimtoolkit.digifootprint.gov.in`). Figures were rendered and read visually.

⚠️ **Do not use the widely-circulated `ipa.nic.in` PDF — that is v2.0 and its palette
differs materially.**

⚠️ **Scope:** §1.2 states the DBIM applies "across all of the **Government of India's**
digital platforms". Lineage examples cover Central Ministry, Central Department, and GoI
PSU. State governments and state corporations are **not named** — for them DBIM is
voluntary but defensible.

---

## 1. Primary palette — six groups, five shades each

Rule: *"Only one colour group must be selected from the primary palette."* Gradients are
allowed between any two variants **of the selected group**.

| Group | Key (darkest) | 2 | 3 | 4 | 5 (lightest) |
|---|---|---|---|---|---|
| Burgundy | `#6C1340` | `#A32966` | `#DB70A6` | `#EBADCC` | `#FAEBF2` |
| Purple | `#29136C` | `#4729A3` | `#8B70DB` | `#BDADEB` | `#EEEBFA` |
| Blue | `#162F6A` | `#214AAB` | `#5279D7` | `#A3BBF3` | `#D2DFFF` |
| **Green** (a deep **teal**) | `#0F5757` | `#2D8686` | `#75BDBD` | `#A6D9D9` | `#D9F2F2` |
| Chrome Yellow | `#5D3E00` | `#916100` | `#DDA73A` | `#F4D390` | `#FFEECC` |
| Cinnamon Red | `#771D1D` | `#A72626` | `#D75151` | `#FAAAAA` | `#FCDADA` |

The **footer must use the key (darkest) shade** of the selected group.

## 2. Functional palette (fixed — not a design choice)

| Name | Hex | Prescribed use |
|---|---|---|
| Linen | `#EBEAEA` | Background behind images; quote/attention backgrounds; component outlines |
| Inclusive (white) | `#FFFFFF` | **Primary page background**; text/icons/emblem on dark; cookie banner |
| Deep Earthy Brown | `#150202` | **Body text on light backgrounds** — note, *not* pure black |
| Black | `#000000` | State Emblem on light backgrounds only |
| Deep Blue | `#1D0A69` | Reserved for Gov.In root websites |
| Liberty Green | `#198754` | Success |
| Mustard Yellow | `#FFC107` | Warning |
| Coral Red | `#DC3545` | Error |
| Blue | `#0D6EFD` | Info; **hyperlink colour** (alongside the selected group's key colour) |
| Grey 01 / 02 / 03 | `#C6C6C6` / `#8E8E8E` / `#606060` | Functional greys |

The four status colours are Bootstrap 5's exactly.

⚠️ **Grey 02 `#8E8E8E` on white is 3.27:1 — it fails WCAG AA for text.** DBIM's palette is
not pre-verified against WCAG (UX4G's own FAQ says the design system gives no compliance
credit). Use Grey 02 for borders/UI only; pick a darker value for muted text.

## 3. Typography

- **Noto Sans is mandatory** — "must be selected as the main typeface". For regional
  languages, "government organizations must use **Noto Sans for all scripts**", Devanagari
  explicitly listed.
- Body text **left-aligned**. Tables: text left, **numbers right**, column headers centred.
- **No ALL-CAPS** for sentences or paragraphs.
- **Line height 1.2–1.5 × type size.** (For Devanagari, override upward to ≥1.7 — matras
  and conjuncts collide at 1.5.)

### Type scale

| Scale | Weights | Desktop | Mobile |
|---|---|---|---|
| Heading 1 | Bold / SemiBold / Medium | **36** | 24 |
| Heading 2 | Bold / SemiBold / Medium | **24** | 20 |
| Heading 3 / Subtitle | Bold / SemiBold / Medium | **20** | 16 |
| Paragraph 1 | Bold / Regular | **16** | 14 |
| Paragraph 2 | Bold / SemiBold / Regular | **14** | 12 |
| Small Text 1 | SemiBold / Regular | **12** | 10 |

This is a **tight, restrained scale** — H1 at 36px is much smaller than typical modern web
design, and is a large part of why government portals read the way they do.

## 4. Iconography and assets

- Icon sizes: **24×24, 32×32, 48×48, 64×64 px only.**
- Icon formats: **PNG, SVG, WEBP only.**
- All icons in **either the key (darkest) colour of the selected group, or white.**
- Logos: JPEG/PNG/SVG/WEBP, **under 100 KB**.
- Banner/header images **≤ 500 KB**.
- Documents uploaded as **accessible PDF**; no editable formats.

## 5. Header

Content splits into:

- **Fixed** — engagement bar / search · user controls (*skip to main content, language
  selection, accessibility controls*) · global navigation menu
- **Dynamic** — organisation name lockup ("Name in Hindi or other language should appear on
  selection of the language") · co-branding, **maximum 2 logos** · login/register

**Header 2** is the variant for *"government organizations other than Ministries and
Departments allowed to use the State Emblem"* — the closest fit for a state corporation:

```
[thin top strip]  🇮🇳  Parent ministry / department name
[main row]  Emblem │ Entity logo + name   [ 🔍 Search… ]   [partner logos]  ⧉ | अ | ♿
[nav row]   Home  Ministry⌄  Offerings⌄  Documents⌄  Media⌄  Connect⌄
            ────  (active item marked with a thick underline)
```

## 6. Footer

**Must contain:** Website Policy (terms of use, privacy, hyperlink, copyright) · Sitemap
(≥2 levels) · Related Links · Help (FAQs, screen reader access, accessibility help, site
certificates) · Feedback · **Last Updated On**.
**May contain:** Archives · Social media links.

> *"The footer must be in the key colour (darkest shade) of the selected colour group."*

Rendered anatomy — a **compact dark band**, not a tall multi-column footer:
`USEFUL LINKS` top-left with three short columns of chevron-prefixed links ·
`SUBSCRIBE FOR UPDATES` top-right with social glyphs and MyGov + india.gov.in badges ·
hairline rule · bottom row with the lineage statement left and `Last updated on:
31.05.2024` right.

**Lineage wording is prescribed by organisation type.** Example for a PSU:
> *"This is the official Website of Gas Authority of India Limited (GAIL), a Public Sector
> Undertaking of the Government of India under the Ministry of Petroleum and Natural Gas."*

## 7. Homepage section stack (Annexure A.4, Figure 49)

Top to bottom, with the prescribed column splits:

1. **Header** — full width, sticky
2. **Top banner carousel** — full width. **1800×338, 1800×500 or 1800×600 px**
   (short-width banners 320×245; central posts 960×244)
3. **Announcements ticker** — full width, thin
4. **PM Quote** — circular portrait + quote in the darkest shade, hyperlinked to source,
   ideally under a year old
5. **Ministry/Department** — 2-col: **~60%** intro prose + sub-section links │ **~40%**
   headshots of Minister and MoS
6. **Key Offerings (~62%)** │ **What's New (~38%)** — Key Offerings is tabbed
   Schemes / Vacancies / Tenders, **5 most recent per tab + "View More"**
7. **Recent Documents (~50%)** │ **User Persona (~25%)** │ **Important Links (~25%)**
8. **Citizen Engagement** — full-bleed **saturated colour block**, 4 equal social cards
9. **Central Posts (~⅔)** │ **Infographics (~⅓)**
10. **Footer carousel** — horizontal logo scroller of initiatives/partners
11. **Footer**

**Visual rhythm (Figure 50):** white page, alternating white / very-light-grey bands, cards
with soft shadow + thin borders, small section headings each preceded by a line-art icon,
chevron-terminated list rows, outlined tile buttons, and **exactly one** saturated
full-bleed colour block before the dark footer.

## 8. Other rules that shape the look

- **Date format: day before month.**
- **Officer listings and ministerial images arranged by seniority.**
- Titles used uniformly (Dr., Shri, Smt., Mr., Ms.).
- CTA buttons: consistent size, uniform padding, **max 3 words**, words that translate
  cleanly into Indian languages, distinct enabled/hover/focus/disabled states.
- Cookie consent banner at the **bottom** of the page, on `#FFFFFF`.

## 9. Certification

**STQC** runs DBIM Compliance Certification against **v3.0**, valid 3 years with annual
surveillance, and states DBIM *"must be implemented in conjunction with the latest version
of GIGW"*.

⚠️ No OM number or applicability date for **state** entities was found on the STQC page.
Do not assert that a state corporation must certify.
