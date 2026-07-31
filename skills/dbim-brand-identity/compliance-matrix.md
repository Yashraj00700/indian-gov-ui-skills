# DBIM v3 compliance checklist — working summary

A restructured, plain-language summary of **Appendix F** of the Digital Brand Identity
Manual v3, for use as a review checklist. Each item cites the DBIM section that governs it,
so you can go to the source.

This is a **derived summary**, not the appendix itself. For the authoritative wording, run
`scripts/fetch-dbim-manual.py` and read Appendix F in `dbim-v3-manual-full-text.txt`, or
open the flipbook at <https://dbimtoolkit.digifootprint.gov.in/dbim-flipbook/index.html>.

There are two checklists. **F.1 applies to every government organization. F.2 applies
additionally to Central Ministries and Departments** — ministries must satisfy both.

---

## F.1 — Generic checklist (all government organizations)

46 items across nine groups.

### A. Colours (4 items)

| # | Check | DBIM § |
|---|---|---|
| 1 | Exactly one colour group chosen from the primary palette, with its variants — verify on **every** page | 2.1 |
| 2 | All other colours (backgrounds, cards, etc.) come from the functional palette | 2.2 |
| 3 | Icons use either the **key colour** (darkest shade of the chosen group) or inclusive white | 3.7 |
| 4 | **Footer background is the key colour** of the chosen group | 5.6 |

### B. Iconography (6 items)

| # | Check | DBIM § |
|---|---|---|
| 5 | Icons follow one consistent style | 3.3 |
| 6 | Icons taken from the DBIM Toolkit set, unless genuinely unavailable there | 3.5 |
| 7 | **PNG, SVG or WEBP only** | 3.7 |
| 8 | Sizes are **24×24, 32×32, 48×48 or 64×64 px** | 3.7 |
| 9 | Proportions retained — never compressed or stretched | 3.7 |
| 10 | Icons over images/banners keep sufficient background contrast | 3.7 |

### C. Typography (8 items)

| # | Check | DBIM § |
|---|---|---|
| 11 | Typeface is **Noto Sans** | 4.1 |
| 12 | Body text left-aligned; tables use left-aligned text, right-aligned numbers, centre-aligned column headers | 4.1.1 |
| 13 | No capital case for long sentences or paragraphs, and **no Hinglish** | 4.1.1 |
| 14 | Type scale matches the DBIM desktop/mobile tables | 4.3.1 |
| 15 | Text colour per DBIM, with optimal contrast against its background | 4.4 |
| 16 | Button sizes consistent, padding uniform throughout | 4.5 |
| 17 | Distinct button styles for **enabled, hover, focus and disabled** | 4.5 |
| 18 | Hover produces a noticeable change on clickable items | 4.5 |

> ⚠️ Item 17 names **focus** as a required distinct state. Pair this with WCAG 2.4.7
> Focus Visible — a hover-only treatment fails both.

### D. Header and footer (7 items)

| # | Check | DBIM § |
|---|---|---|
| 19 | State Emblem obtained from an authorized source | 5.1 |
| 20 | Emblem in correct ratio, never scaled disproportionately | 5.1 |
| 21 | Website naming matches the organization type (Ministry / Department / other) | 5.2 |
| 22 | Logo lockup is black on white, or white on dark | 5.3 |
| 23 | Header components chosen from DBIM per organization type | 5.4 |
| 24 | **All** subcomponents of the generic header are enabled and accessible | 5.4 |
| 25 | Footer shows every mandated key information element, plus lineage | 5.6 |

### E. Logo (4 items)

| # | Check | DBIM § |
|---|---|---|
| 26 | Accurate, correct logos used | 5.5 |
| 27 | Not scaled disproportionately | 5.5 |
| 28 | **JPEG/JPG, PNG, SVG or WEBP only** | 5.5 |
| 29 | Each logo **under 100 KB** | 5.5 |

### F. Imagery (8 items)

| # | Check | DBIM § |
|---|---|---|
| 30 | Background images **< 500 KB** | 6.1.1 |
| 31 | Banner and header images **< 500 KB** | 6.1.1 |
| 32 | Thumbnails **< 100 KB** | 6.1.1 |
| 33 | High-resolution images **< 5 MB** | 6.1.1 |
| 34 | **JPEG/JPG, PNG or WEBP only** | 6.1.1 |
| 35 | Thumbnails provided for high-res images, with a way to view/download the original | 6.1.1 |
| 36 | Permissions and licences obtained; no third-party ownership watermarks | 6.1.3 |
| 37 | Headshots follow the DBIM specification (1:1, white background, face fills 50%) | 6.1.4 |

> Note item 34 lists **JPEG/PNG/WEBP** for images, while item 28 allows **SVG** for logos
> and item 7 allows **SVG** for icons. The three lists genuinely differ — don't merge them.

### G. Content (5 items)

| # | Check | DBIM § |
|---|---|---|
| 38 | All content complete and up to date | A.5.6 |
| 39 | Free of spelling/grammar errors; **no Hinglish** | 7.1.3.3 |
| 40 | **Central Content Publishing System (CCPS) integrated** | 7.4 |
| 41 | Clear consent for personalisation, obtained **in the user's preferred language** | 7.6.1 |
| 42 | Cookie consent banner at the **bottom** of the page, offering accept / reject / customise | 7.6.1 |

> Item 42 is specific: a reject option is required, and "customise" means real granularity.
> A banner with only "Accept" fails, and also sits badly against DPDP Act expectations.

### H. Search (3 items)

| # | Check | DBIM § |
|---|---|---|
| 43 | Search works | 9 |
| 44 | Search returns relevant results across **HTML, PDF and image metadata** | 9 |
| 45 | Metadata, persona tags and keywords supplied to aid searchability | A.5.6 |

### I. Performance (1 item)

| # | Check | DBIM § |
|---|---|---|
| 46 | Responsive across multiple screen sizes | 10.2 |

---

## F.2 — Additional checklist for Central Ministries and Departments

34 further items, applied **on top of** F.1.

### A. Information architecture

| # | Check | DBIM § |
|---|---|---|
| 1 | Content follows the ministry/department-specific information architecture | A.1 |

### B. Ministry personas

| # | Check | DBIM § |
|---|---|---|
| 2 | Relevant personas shortlisted and shown on the homepage | A.2 |
| 3 | Persona-based navigation shows content relevant to the selected persona | A.2 |
| 4 | Content tagged against personas | A.3 |

### C. Homepage

| # | Check | DBIM § |
|---|---|---|
| 5 | Homepage components per DBIM | A.4 |
| 6 | Social media handles integrated | A.4 |

### D. PM quote block

| # | Check | DBIM § |
|---|---|---|
| 7 | Image of the Hon'ble PM has a **transparent background** | A.4 |
| 8 | PM image and quote obtained from authorized sources | A.4 |
| 9 | A PM quote relevant to the ministry/department appears on the homepage | A.4 |
| 10 | Quote follows the prescribed DBIM format | A.4 |

### E. Content sections

| # | Check | DBIM § |
|---|---|---|
| 11 | Objectives and functions presented as a **list** | A.5.1.1 |
| 12 | Correct Minister names and portfolios on the Our Team page | A.5.1.2 |
| 13 | Organization hierarchy depicted correctly | A.5.1.2 |
| 14 | Names of departments, organizations and attached offices correct | A.5.1.3 |
| 15 | Offering and document names **≤ 150 characters** | A.5.2 |
| 16 | Vacancies page fully updated | A.5.2.2 |
| 17 | Tenders page: valid tender-portal link; Tender ID **≤ 50 characters** and error-free | A.5.2.3 |
| 18 | Periodic documents versioned, with release date | A.5.3 |
| 19 | Documents & Resources titles suitable and **≤ 250 characters** | A.5.3, A.5.4 |
| 20 | Videos carry appropriate **captions/subtitles** and a date | A.5.4.2 |
| 21 | Contact page lists accurate, current details for the **CIO, Web Information Manager, Appellate Authority and Public Information Officer** | A.5.5 |
| 22 | Geotagging on the Contact page is correct | A.5.5 |

### F. Mandatory content directives

| # | Check | DBIM § |
|---|---|---|
| 23 | All uploaded content complete and up to date | A.5.6 |
| 24 | Accuracy assured through a **multi-level CMS workflow (at least 2 levels)** | A.5.6 |
| 25 | Titles (Dr., Shri, Smt., Mr., Ms.) used **uniformly** | A.5.6 |
| 26 | Documents, presentations and brochures uploaded as **accessible PDF** — no editable formats | A.5.6 |
| 27 | **Date format puts the day before the month** | A.5.6 |
| 28 | External links secure (HTTPS), clearly identifiable, periodically validated | A.5.6 |
| 29 | Archival section present; outdated content archived with an archival date | A.5.6 |
| 30 | **Ministerial images and officer listings arranged by seniority** | A.5.6 |

### G. Forms

| # | Check | DBIM § |
|---|---|---|
| 31 | Instructions for filling the form appear **at the start** | B |
| 32 | Forms are **keyboard-friendly** | B |
| 33 | Mandatory fields marked with `*` or "Required" **alongside the label** | B |
| 34 | **Labels are clickable** to select the field | B |

> Items 31–34 map onto WCAG 3.3.2 (Labels or Instructions), 2.1.1 (Keyboard) and
> 1.3.1 (Info and Relationships). Item 34 is just a correctly associated
> `<label for>` — the cheapest item on this list and one of the most often missed.

---

## Fast review order

If you are auditing an existing site and want the highest hit rate first:

1. **Footer background = key colour** (F.1 #4) — visible in one glance, very often wrong
2. **Icon formats and sizes** (F.1 #7–8) — grep the asset folder
3. **Logo under 100 KB** (F.1 #29) and **image weight budgets** (F.1 #30–33) — one script
4. **Focus state distinct from hover** (F.1 #17) — also a WCAG failure
5. **Cookie banner offers reject** (F.1 #42)
6. **Labels clickable** (F.2 #34) — grep for `<label` without `for=`
7. **Date format day-first** (F.2 #27)
8. **Officers listed by seniority** (F.2 #30)
