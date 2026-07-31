# GIGW 3.0 — requirements reference

Guidelines for Indian Government Websites, Mobile Apps and Portals, Version 3.0.
Read from the official PDF (`cdnbbsr.s3waas.gov.in/.../2025021775.pdf`). Quotes verbatim.

**Current as of July 2026** — no 3.1 or 4.0 exists.

## Structure of the document

1 Introduction · 2 Scope & Objective · 3 New features · 4 Focus Areas ·
**5 Guidelines: 5.1 Quality (p.32) · 5.2 Accessibility (p.47) · 5.3 Cybersecurity (p.80) ·
5.4 Lifecycle management (p.92)** · Annexure I Committee ·
**Annexure II Matrix for checking conformity (p.100)** · III Terms ·
IV Role of Web Information Manager.

Every guideline is written in five parts:
*Statement · Benefit · Government organisation action · Developer action · Evaluator action.*

## Scope

Applies to Central and State government websites/apps **at any organisational level** —
"must comply".

> *"It is recommended that browser-based intranet applications should also follow these
> guidelines."*

Read precisely: **recommended, not mandated,** for intranet applications. (This does *not*
let a staff-facing admin panel off the WCAG hook — see `admin-patterns.md`.)

---

## §5.1.18 — Minimum content (the one everyone cites)

> **Minimum content on the homepage/homescreen of a website/app**
> (a) Government organisation name (alternatively, the name of the project, service etc. as applicable);
> (b) State emblem of India/Logo (as applicable);
> (c) About the government organisation (including its main activities and functions);
> (d) Link to all the major modules/sections of the site;
> (e) Link to all the citizen services offered by the government organisation;
> (f) Link to the 'Contact us' page of the website/app;
> (g) Link to the "Feedback" page;
> (h) Link to national portal;
> (i) Search/Site Map; and
> (j) Terms and conditions of use.
>
> **Minimum Content on subsequent pages/screens**
> (a) Self-explanatory title of the page/screen;
> (b) Link to the homepage/homescreen;
> (c) Link to the parent section/top module of the individual page/screen;
> (d) Ownership (name of the government organisation owning the website/app); and
> (e) Link to the "Contact us" page.

⚠️ **Note what is absent: the word "breadcrumb" does not appear anywhere in GIGW 3.0.**
A case-insensitive search of the full document returns zero hits. Breadcrumbs are one way
to satisfy (b) and (c); they are not themselves required. The nearest related clauses are
**5.2.31** ("more than one way is available to locate a web page") and **5.2.44**
(consistent navigation).

---

## Other clauses that shape the page

| Clause | Requirement |
|---|---|
| **5.1.1** | Emblem/logo "in proper ratio and colour, prominently displayed on the homepage". State governments display **their own emblem**; PSUs and autonomous bodies display **their official logo**. Must comply with the State Emblem of India (Prohibition of Improper Use) Act, 2005. Logo images need alt text. |
| **5.1.2** | Ownership information on the homepage **and all important entry pages**; every page must be a standalone entity in ownership, navigation and context. Developer action: display ownership "**either in the header or footer**". |
| **5.1.5** | Homepage displays the **last updated / reviewed date** — and so must "every important entry page/screen". |
| **5.1.6** | Document links must declare **file type and size**. |
| **5.1.11** | **Feedback mechanism.** (Collecting feedback nobody can read does not satisfy this — close the loop.) |
| **5.1.12** | Prominent link to the **National Portal (india.gov.in)** from the homepage; NPI pages must open in a **new browser window**. |
| **5.1.14** | **Help section linked from all pages**, "displayed in a consistent location across the website". |
| **5.1.18** | Minimum content (above). Also the clause commonly cited for **search and sitemap**. |
| **5.1.23** | Consistent IA, navigation scheme, terminology and visual branding across all of the organisation's sites; developers must build **templates with common IA and configurable components**. |
| **5.3.1** | **Security audit clearance before going live.** Hard gate. |
| **5.3.2 A(a)** | **Hosting must be within India.** |
| **5.4.3** | Policies approved by the Web Information Manager: Copyright · Content Contribution, Moderation & Approval (CMAP) · Content Archival · Content Review · **Hyperlinking** · **Terms & Conditions** · Website Monitoring Plan. Citizen-facing ones (copyright, privacy, T&C) **must be published on the site**. |
| **5.4.10** | Site must be **bilingual with a prominent language selection link**; Unicode. |

## §5.2 Accessibility

GIGW 3.0 adopts **WCAG 2.1 Level AA**. Criteria explicitly referenced in the text include:

- **1.4.3** Contrast (minimum)
- **1.4.4** Resize text — **to 200% without assistive technology**
- **1.4.12** Text spacing — line height ≥ **1.5×** font size, paragraph spacing ≥ **2×**,
  letter spacing ≥ **0.12×**, word spacing ≥ **0.16×**
- **2.4.1** Bypass blocks (skip links)
- **5.2.31** More than one way to locate a page
- **5.2.44** Consistent navigation

⚠️ **GIGW 3.0 does not name an "accessibility toolbar", "A- A A+", or a contrast-toggle
widget.** What it requires is the criteria above. The widget is a de-facto Indian
convention that satisfies 1.4.4 visibly; DBIM separately lists "accessibility controls"
among header user-controls.

## Unverified claims to avoid repeating

- **"GIGW 3.0 has 88 mandatory guidelines"** and the **MUST/SHOULD/MAY** (Mandatory /
  Advisory / Voluntary) taxonomy — **not found in the v3.0 PDF.** A search for those terms
  as guideline categories returns nothing relevant. The framing may be inherited from
  GIGW 2.0 or live only on `guidelines.india.gov.in`. Do not cite the "88" figure.

## Related regimes

- **CERT-In directions, 28 Apr 2022** — logs of all ICT systems retained **180 rolling
  days, within Indian jurisdiction**.
- **STQC** — DBIM Compliance Certification; also the body behind the requirement that an
  **IAAP-certified auditor** report precede GIGW evaluation (OM dated 30.06.2025,
  applying from 01.10.2025).
- **S3WaaS** — NIC's WordPress-based GIGW-compliant template platform, 3,100+ sites.
  Free for districts, Raj Bhavans, state portals, divisional commissioners and CMs —
  **a state corporation falls under the paid model.**
