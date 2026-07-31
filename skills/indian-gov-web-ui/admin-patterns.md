# Admin / CMS patterns for government content

For staff-facing panels that edit government content. Patterns verified against Strapi,
Directus, Sanity, Payload, WordPress, Statamic, Craft, plus GOV.UK, USWDS, MOJ, Cloudscape,
Shopify Polaris and Drupal Claro.

---

## 1. Does WCAG apply to a staff-only admin panel? Yes.

This is contested by developers and shouldn't be.

- **WCAG itself draws no public/internal distinction.** Conformance is defined for
  *complete processes* — so edit → save → confirm is the unit, not one screen.
- **SC 3.3.4 Error Prevention (Legal, Financial, Data)** — AA — explicitly covers pages
  that *"modify or delete user-controllable data in data storage systems"*. **That is
  precisely what a CMS admin is.** Satisfy at least one of: **Reversible** (revision
  history + restore), **Checked** (validation with correction opportunity), **Confirmed**
  (a review step before committing).
- **SC 4.1.3 Status Messages** — AA — a "Saved" confirmation must be programmatically
  determinable **without receiving focus**. `role="status"` for success, `role="alert"`
  for errors. A silent toast fails this.
- **US Section 508** — `E203.1` requires employees with disabilities to have **comparable**
  access; `E205` explicitly enumerates templates, forms and *"intranet content designed as
  a Web page"* at WCAG A+AA. Persuasive comparative authority.
- **UK 2018 Regulations** — the intranet exemption is a **legacy grandfather clause** for
  content published before 23 Sep 2019 *unless materially revised*. A newly built admin
  panel gets **no exemption**.
- **India** — no authority found that expressly binds staff-facing systems. GIGW's
  "recommended" line for intranet applications is the closest. The stronger argument is
  **employment law**: an employee with a disability required to use the panel to do their
  job engages the RPwD Act's non-discrimination and reasonable-accommodation duties.
  *(Verify section numbers before citing.)*

**Best implemented reference: Drupal's Claro admin theme** — explicitly targets WCAG 2.1
AA. 16px base font, 14px labels / 16px values, **icon target areas ≥ 24×24px**, **all links
underlined by default in both light and dark**, consistent focus styles everywhere,
tested against **Windows High Contrast / forced-colors mode**.

---

## 2. Shell — use Craft's region vocabulary

Craft CMS has the best-documented admin anatomy:

- **global sidebar** (with an explicit "Toggle sidebar" control)
- **global header** — breadcrumbs + screen actions + user menu
- **main container** → header / secondary navigation / content area (tabbed, **tab in the
  URL hash**) / **nested sidebar** for metadata
- **slideouts** for editing related records, with the side as a user preference

Recurring across all seven CMSs: persistent left nav for *sections*, top-right for *this
document's actions*, a narrower right rail for metadata. **Save is never in the side nav.**

**GDS design principles for admin interfaces** (Henry Hadlow, 25 Sep 2015 — not superseded):
1. Make it look like the public service — reuse the patterns.
2. Start with needs — don't render database rows with CRUD buttons.
3. Be consistent, not uniform.
4. **Multiple things per page** — staff know the process; optimise for speed.
5. **Use full browser width** — density helps task-switching. Don't constrain an admin to
   the public site's reading measure.

The **MOJ Design System** ships what GOV.UK lacks for caseworking: sortable table,
pagination, filter, multi-select, multi-file upload, progress tracker, timeline, side
navigation, timeout warning, interruption card.

---

## 3. Draft / publish

**The universal structural decision: the draft is a separate object; editing never touches
the live record.**

| CMS | Statuses | Notable |
|---|---|---|
| Strapi | Draft / Published / **Modified** | Published tab is read-only. **Publish is per-locale.** |
| Payload | Draft / Published / **Changed** | `_status` field, optional autosave |
| Sanity | draft doc + **"Draft" badge** | Autosaves as you type; **orange border on the right edge of changed fields**; perspective switcher turns green in published mode |
| Directus | version dropdown, defaults "Published" | **Field-level diff modal — accept/reject individual changes before publish** |
| Statamic | working copy | Revisions carry an author **note, like a commit message** |
| WordPress | Draft → "Saved" | **Pre-publish panel requires a second click**; Site Editor's save-review modal lists **every changed entity with a checkbox, all checked by default** |

**Two patterns worth copying outright:**
- **WordPress's save-review modal** — when one edit touches a page *and* shared nav/footer,
  list them with per-item checkboxes. This is also your SC 3.3.4 "Confirmed" leg.
- **Directus's accept/reject-per-field diff** before publish.

---

## 4. Dirty state and unsaved changes

Show **three signals simultaneously**: the save bar appears · an "Edited" badge on the
record visible from list views · a navigation-away confirmation.

- **Statamic** has a documented **multi-source dirty registry** — `dirty.add(name)` /
  `dirty.remove(name)`; the form is clean only when all sources are clean. Ideal when
  blocks, nav, footer and a media picker each mark dirty independently.
- **Craft** auto-saves every change to a **provisional draft**; returning shows an
  "unsaved changes" banner with Save / Discard / Create draft.
- **Cloudscape**: in-page navigation → an in-page modal headed **"Leave page"** with
  buttons **"Leave" / "Cancel"**; browser-level (tab close, reload) → native
  `beforeunload`. **Don't** warn when nothing changed; **don't** offer a permanent opt-out.

**Next.js implementation gap (important):** `<Link onNavigate>` (v15.3.0+) lets you
`preventDefault()` client-side navigation, and the official docs have a
`NavigationBlockerProvider` recipe. But `onNavigate` does **not** fire for external URLs,
modifier-key clicks, `download` links, or `router.push()`. You still need `beforeunload`
for tab close/reload, **and** separate handling for browser back/forward.

---

## 5. Save bar

Three independent design systems converge: **bottom-fixed, visible only when dirty, two
actions.**

- **Message follows {adjective}+{noun}** — "**Unsaved changes**", not a sentence (Polaris).
- **Buttons are strong verbs with no noun** — "**Save**", "**Discard**" — explicitly *not*
  "Save changes" (Polaris).
- **Never disable the submit button** (Cloudscape).

⚠️ **Accessibility trap nobody mentions:** a fixed bottom bar can fail **WCAG 1.4.10
Reflow (AA)** at 400% zoom by eating the viewport. **W3C technique C34** is the fix — wrap
sticky positioning in `@media (min-height: 480px)`, falling back to `position: static`
below that.

---

## 6. Errors — GOV.UK's pattern, precisely

- **Error summary** at the top of `<main>`, **above the `<h1>`**, headed
  **"There is a problem"**. **Always show it, even for a single error.** Show it **and**
  inline messages, **worded identically**.
- Prefix `<title>` with **`Error: `**.
- `role="alert"` goes on an **inner div**, not the root — deliberate, to avoid a
  screen-reader race condition. No `aria-labelledby`, no author `tabindex`.
- Move focus to the summary on load.
- **Link targets:** single field → that field's id · date input → **first errored**
  sub-field · radios/checkboxes → **first** control in the group.
- **On click:** find the legend (always, for radio/checkbox) or label, **scroll it into
  view**, then `focus({preventScroll: true})` the input — so the question is on screen when
  focus lands.
- Field order is **legend → hint → error message → input**. Red left border on the group.
  `aria-describedby` links hint + error ids. **Never clear fields on error.**
- **Validate on submit**, not on blur. (USWDS and Cloudscape disagree and endorse inline
  validation. Follow GOV.UK: its pattern is what an **IAAP-certified auditor will
  recognise**, and it has published research. Take one thing from Cloudscape: don't disable
  the submit button.)

**Writing errors** — instruction when empty ("Enter your first name"), description when
wrong ("Name must be 35 characters or less"). Banned: jargon, error codes, "forbidden",
"illegal", "you forgot", "please", "sorry", "valid"/"invalid", jokes. Explicitly named as
wrong: **"An error occurred"**, **"This field is required"**, **"Fill in the field"**.

⚠️ For a bilingual site, GOV.UK's visually-hidden "Error:" prefix is
`visuallyHiddenText`-overridable — **supply the regional-language equivalent**, don't ship
the English string on a Marathi page.

---

## 7. Bilingual editing

Three models exist; only one is truly side-by-side.

- **(a) Locale switcher, one language at a time** — Strapi, Payload, Sanity, Directus.
  Strapi offers "fill in with the values of another chosen locale" to seed a translation.
- **(b) Per-locale record with per-field control over what translates** — Craft
  (**Translation Method per field**; by default a field stores the *same* value across all
  sites) and Statamic (**globe icon** marks a field "Localizable"; **non-localizable fields
  render read-only when editing a localization**; undefined values inherit from origin).
- **(c) True side-by-side** — rare. **Umbraco "Open in Split view"** shows two languages at
  once, with "Shared across cultures" tags and a publish dialog that selects one or several
  languages. WPML's Advanced Translation Editor does source/target side-by-side with **safe
  HTML editing so translators cannot break markup**.

**Recommended for a statutorily bilingual site:** adopt **(b) + (c)**. Per-field
translatable flag as the *data model* — so a loan-ceiling figure stays identical across
languages **by configuration, not editor discipline** — with split view as the editing
mode. Put the locale control **inside the record's own sidebar**, not only in a global
switcher, so staff never lose their place. Decide deliberately whether the two languages
**publish together or separately** (Strapi's is per-locale).

⚠️ **Devanagari:** character counters and `maxlength` must count **grapheme clusters** via
`Intl.Segmenter`, not `String.length`.

---

## 8. Media library

- Offer **grid and list**; default **grid** for images.
- **Alt text is a field on the asset, not on the usage** — universal across all seven CMSs.
- **No mainstream CMS enforces alt text or blocks publish on it.** If you gate on it you
  are ahead of the state of the art.
- But "required alt text" is the **wrong rule**. Per the W3C decision tree: informative →
  brief description; **decorative → `alt=""`**; functional → describe the function; image of
  text → the text. **Require either alt text or an explicit "decorative" checkbox that
  writes `alt=""`.** Follow Craft: **never fabricate alt text; omit the attribute rather
  than emit a generic one.**
- **"Where is this used" is weak everywhere** — WordPress shows first parent only; Craft has
  nothing native (open feature request). **Building a real usage panel beats all of them.**
  Warn or block on delete when references exist.
- **Bulk actions: a floating toolbar pinned to the bottom whenever ≥1 item is selected**
  (Statamic, Craft) beats a dropdown + Apply.

---

## 9. Reordering — an accessibility trap

Drag-and-drop reordering of nav trees is standard and is a conformance risk.

- **SC 2.5.7 Dragging Movements** (AA, WCAG **2.2**) — all drag functionality must be
  achievable **by single pointer without dragging**. The Understanding document's own
  example is a sortable list offering **adjacent up/down controls**. Meeting SC 2.1.1
  Keyboard does **not** satisfy 2.5.7 — they are evaluated independently.
- At a WCAG **2.1** bar 2.5.7 doesn't apply, but **2.1.1 Keyboard (A) does**. Ship up/down
  buttons alongside any drag affordance — they cost almost nothing and cover both.
- Keyboard + screen-reader model (Salesforce): arrow keys navigate, **Space grabs**, arrows
  move, Space drops, with live-region announcements —
  *"[Item], grabbed. Current position in list: 1 of 4…"* → *"…dropped. Final position: 2 of 4"*.

---

## 10. Activity log / audit trail

**None of the seven CMSs has a native audit log** — all leave it to plugins. Revisions carry
author + timestamp per record and nothing more. A real activity log is a **differentiator,
not table stakes.**

- **Surface the same log in three places** (WordPress's Simple History): a dashboard widget,
  a compact admin-bar view, and a full page with search + filters (actor / action / object /
  date range). Add **CSV export** — an auditor will want it.
- **Restore must be append-only** (Craft): restoring **copies the revision forward and saves
  the current state as a new revision**. History is never rewound. Statamic's restore targets
  the *working copy* when published, so the live page is never retroactively altered.
- **Retention: 180 rolling days within Indian jurisdiction** (CERT-In directions,
  28 Apr 2022).

---

## 11. Dashboard KPI cards

From Cloudscape (the only authoritative source found):

- **12-column grid.** Small item = 3 cols, medium/large = 6/9, **extra-large = 12 for key
  metrics.** One column at small breakpoints.
- Item header = title + optional description / counter / info link. Actions in an **icon
  dropdown**, ordered: preferences → required actions by frequency → **Remove last**.
- **"One item should serve one definitive user goal."** Combine at most **two**
  visualisation types per item.
- **Don't show long data lists** (logs) in a dashboard item. Offer a "View all" link instead.
- Use **key-value pairs** for status; **use a hyphen (`-`) for empty values.**

⚠️ **Never build KPI cards that imply live figures when the data is a snapshot.** Label
provenance and an as-of date on the card itself.

---

## 12. Accessibility features worth copying (Craft's user preferences)

The single most copyable set for an admin panel:

- **Four skip links** — to main section, left sidebar, content, right sidebar.
- **Labelled ARIA landmarks** per nav type (primary, breadcrumb, secondary) plus `status`
  regions.
- **Shape-based status indicators, not colour alone** — a direct answer to SC 1.4.1.
- **Always-underline links** toggle.
- **"Disable autofocus"** — prevents unexpected focus movement.
- **User-selectable notification duration: 2s / 5s / 10s / indefinite.** This matters
  enormously — a 3-second toast is unusable for screen-reader and low-vision users.

---

## 13. Session timeout

No GOV.UK pattern exists. The de-facto cross-government pattern is **HMRC's**: 15-minute
timeout, warn at 13 minutes, countdown under 1 minute, accessible blocking modal,
*"For your security, we will sign you out in 2 minutes"*, **Escape = stay signed in**,
optional `BroadcastChannel` cross-tab sync. DWP maps it to **SC 2.2.1 Timing Adjustable (A)**.
