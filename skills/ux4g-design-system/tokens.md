# UX4G v3.0.18 — verified token reference

Every value below was extracted from the shipped CSS at
`https://cdn.ux4g.gov.in/UX4G@3.0.18/` (145 files) on 30 Jul 2026.
Nothing here is recalled or inferred.

**870 custom properties** are defined across the tree:

- `semantic/` — 361 tokens
- `tokens/` — 355 tokens
- `components/` — 129 tokens
- `utilities/` — 16 tokens
- `themes/` — 8 tokens
- `pattern/` — 1 tokens

---

## The two-layer model

UX4G defines **primitive** tokens (raw values, numeric names) in `tokens/`, then a
**semantic** layer in `semantic/` that aliases them to intent-named tokens.
**Use the semantic layer in application code.** Primitives are the palette that
semantics are built from.

---

## Spacing — primitive scale

Irregular by design: note the 6px and 20px steps, and the 360px top step.

| Token | Value |
|---|---|
| `--ux4g-space-1` | `2px` |
| `--ux4g-space-2` | `4px` |
| `--ux4g-space-3` | `6px` |
| `--ux4g-space-4` | `8px` |
| `--ux4g-space-5` | `12px` |
| `--ux4g-space-6` | `16px` |
| `--ux4g-space-7` | `20px` |
| `--ux4g-space-8` | `24px` |
| `--ux4g-space-9` | `32px` |
| `--ux4g-space-10` | `40px` |
| `--ux4g-space-11` | `48px` |
| `--ux4g-space-12` | `56px` |
| `--ux4g-space-13` | `64px` |
| `--ux4g-space-14` | `80px` |
| `--ux4g-space-15` | `120px` |
| `--ux4g-space-16` | `360px` |
| `--ux4g-space-none` | `0px` |

## Spacing — semantic (use these)

UX4G uses an **inline / stack / section** spacing model, not a single t-shirt scale.
`inline-*` = horizontal rhythm, `stack-*` = vertical rhythm, `section-*` = page bands.

| Token | Value |
|---|---|
| `--ux4g-inline-2xs` | `var(--ux4g-space-1)` |
| `--ux4g-inline-l` | `var(--ux4g-space-6)` |
| `--ux4g-inline-m` | `var(--ux4g-space-5)` |
| `--ux4g-inline-none` | `var(--ux4g-space-none)` |
| `--ux4g-inline-s` | `var(--ux4g-space-4)` |
| `--ux4g-inline-xl` | `var(--ux4g-space-9)` |
| `--ux4g-inline-xs` | `var(--ux4g-space-2)` |
| `--ux4g-margin-2xl` | `var(--ux4g-space-9)` |
| `--ux4g-margin-2xs` | `var(--ux4g-space-2)` |
| `--ux4g-margin-3xs` | `var(--ux4g-space-1)` |
| `--ux4g-margin-l` | `var(--ux4g-space-7)` |
| `--ux4g-margin-m` | `var(--ux4g-space-6)` |
| `--ux4g-margin-none` | `var(--ux4g-space-none)` |
| `--ux4g-margin-s` | `var(--ux4g-space-5)` |
| `--ux4g-margin-xl` | `var(--ux4g-space-8)` |
| `--ux4g-margin-xs` | `var(--ux4g-space-4)` |
| `--ux4g-padding-2xl` | `var(--ux4g-space-9)` |
| `--ux4g-padding-2xs` | `var(--ux4g-space-2)` |
| `--ux4g-padding-3xl` | `var(--ux4g-space-15)` |
| `--ux4g-padding-3xs` | `var(--ux4g-space-1)` |
| `--ux4g-padding-4xl` | `var(--ux4g-space-16)` |
| `--ux4g-padding-l` | `var(--ux4g-space-7)` |
| `--ux4g-padding-m` | `var(--ux4g-space-6)` |
| `--ux4g-padding-none` | `var(--ux4g-space-none)` |
| `--ux4g-padding-s` | `var(--ux4g-space-5)` |
| `--ux4g-padding-xl` | `var(--ux4g-space-8)` |
| `--ux4g-padding-xs` | `var(--ux4g-space-4)` |
| `--ux4g-section-2xl` | `var(--ux4g-space-14)` |
| `--ux4g-section-l` | `var(--ux4g-space-12)` |
| `--ux4g-section-m` | `var(--ux4g-space-11)` |
| `--ux4g-section-none` | `var(--ux4g-space-none)` |
| `--ux4g-section-s` | `var(--ux4g-space-9)` |
| `--ux4g-section-xl` | `var(--ux4g-space-13)` |
| `--ux4g-section-xs` | `var(--ux4g-space-8)` |
| `--ux4g-spacing-3` | `var(--ux4g-space-3)` |
| `--ux4g-spacing-none` | `var(--ux4g-space-none)` |
| `--ux4g-stack-2xs` | `var(--ux4g-space-2)` |
| `--ux4g-stack-l` | `var(--ux4g-space-8)` |
| `--ux4g-stack-m` | `var(--ux4g-space-6)` |
| `--ux4g-stack-none` | `var(--ux4g-space-none)` |
| `--ux4g-stack-s` | `var(--ux4g-space-5)` |
| `--ux4g-stack-xl` | `var(--ux4g-space-9)` |
| `--ux4g-stack-xs` | `var(--ux4g-space-4)` |

## Radius — primitive

| Token | Value |
|---|---|
| `--ux4g-radius-0` | `0px` |
| `--ux4g-radius-1` | `2px` |
| `--ux4g-radius-2` | `4px` |
| `--ux4g-radius-3` | `8px` |
| `--ux4g-radius-4` | `12px` |
| `--ux4g-radius-5` | `16px` |
| `--ux4g-radius-6` | `24px` |
| `--ux4g-radius-circular` | `999px` |

## Radius — semantic

| Token | Value |
|---|---|
| `--ux4g-radius-2xl` | `var(--ux4g-radius-6)` |
| `--ux4g-radius-full` | `var(--ux4g-radius-circular)` |
| `--ux4g-radius-lg` | `var(--ux4g-radius-4)` |
| `--ux4g-radius-md` | `var(--ux4g-radius-3)` |
| `--ux4g-radius-none` | `var(--ux4g-radius-0)` |
| `--ux4g-radius-sm` | `var(--ux4g-radius-2)` |
| `--ux4g-radius-xl` | `var(--ux4g-radius-5)` |
| `--ux4g-radius-xs` | `var(--ux4g-radius-1)` |

## Typography — primitive

| Token | Value |
|---|---|
| `--ux4g-font-family-base` | `"Noto Sans", system-ui, sans-serif` |
| `--ux4g-font-family-display` | `"Noto Sans Display", "Noto Sans", sans-serif` |
| `--ux4g-font-weight-bold` | `700` |
| `--ux4g-font-weight-display-bold` | `700` |
| `--ux4g-font-weight-display-semibold` | `600` |
| `--ux4g-font-weight-medium` | `500` |
| `--ux4g-font-weight-regular` | `400` |
| `--ux4g-font-weight-semibold` | `600` |
| `--ux4g-line-height-14` | `0.875rem` |
| `--ux4g-line-height-16` | `1rem` |
| `--ux4g-line-height-18` | `1.125rem` |
| `--ux4g-line-height-20` | `1.25rem` |
| `--ux4g-line-height-24` | `1.5rem` |
| `--ux4g-line-height-28` | `1.75rem` |
| `--ux4g-line-height-32` | `2rem` |
| `--ux4g-line-height-36` | `2.25rem` |
| `--ux4g-line-height-44` | `2.75rem` |
| `--ux4g-line-height-52` | `3.25rem` |
| `--ux4g-line-height-72` | `4.5rem` |
| `--ux4g-line-height-80` | `5rem` |
| `--ux4g-size-8` | `0.5rem` |
| `--ux4g-size-10` | `0.625rem` |
| `--ux4g-size-11` | `0.6875rem` |
| `--ux4g-size-12` | `0.75rem` |
| `--ux4g-size-14` | `0.875rem` |
| `--ux4g-size-16` | `1rem` |
| `--ux4g-size-18` | `1.125rem` |
| `--ux4g-size-20` | `1.25rem` |
| `--ux4g-size-24` | `1.5rem` |
| `--ux4g-size-28` | `1.75rem` |
| `--ux4g-size-32` | `2rem` |
| `--ux4g-size-36` | `2.25rem` |
| `--ux4g-size-40` | `2.5rem` |
| `--ux4g-size-48` | `3rem` |
| `--ux4g-size-52` | `3.25rem` |
| `--ux4g-size-56` | `3.5rem` |
| `--ux4g-size-60` | `3.75rem` |
| `--ux4g-size-64` | `4rem` |
| `--ux4g-size-80` | `5rem` |
| `--ux4g-size-120` | `7.5rem` |

## Typography — semantic

Font size is `--ux4g-fs-<px>`, line height `--ux4g-lh-<px>`, weight `--ux4g-fw-<name>`.

| Token | Value |
|---|---|
| `--ux4g-ff` | `var(--ux4g-font-family-base)` |
| `--ux4g-ff-display` | `var(--ux4g-font-family-display)` |
| `--ux4g-fs-8` | `var(--ux4g-size-8)` |
| `--ux4g-fs-11` | `var(--ux4g-size-11)` |
| `--ux4g-fs-12` | `var(--ux4g-size-12)` |
| `--ux4g-fs-14` | `var(--ux4g-size-14)` |
| `--ux4g-fs-16` | `var(--ux4g-size-16)` |
| `--ux4g-fs-18` | `var(--ux4g-size-18)` |
| `--ux4g-fs-20` | `var(--ux4g-size-20)` |
| `--ux4g-fs-24` | `var(--ux4g-size-24)` |
| `--ux4g-fs-28` | `var(--ux4g-size-28)` |
| `--ux4g-fs-32` | `var(--ux4g-size-32)` |
| `--ux4g-fs-36` | `var(--ux4g-size-36)` |
| `--ux4g-fs-40` | `var(--ux4g-size-40)` |
| `--ux4g-fs-48` | `var(--ux4g-size-48)` |
| `--ux4g-fs-52` | `var(--ux4g-size-52)` |
| `--ux4g-fs-60` | `var(--ux4g-size-60)` |
| `--ux4g-fw-bold` | `var(--ux4g-font-weight-bold)` |
| `--ux4g-fw-display-bold` | `var(--ux4g-font-weight-display-bold)` |
| `--ux4g-fw-display-semibold` | `var(--ux4g-font-weight-display-semibold)` |
| `--ux4g-fw-medium` | `var(--ux4g-font-weight-medium)` |
| `--ux4g-fw-regular` | `var(--ux4g-font-weight-regular)` |
| `--ux4g-fw-semibold` | `var(--ux4g-font-weight-semibold)` |
| `--ux4g-lh-14` | `var(--ux4g-line-height-14)` |
| `--ux4g-lh-16` | `var(--ux4g-line-height-16)` |
| `--ux4g-lh-18` | `var(--ux4g-line-height-18)` |
| `--ux4g-lh-20` | `var(--ux4g-line-height-20)` |
| `--ux4g-lh-24` | `var(--ux4g-line-height-24)` |
| `--ux4g-lh-28` | `var(--ux4g-line-height-28)` |
| `--ux4g-lh-32` | `var(--ux4g-line-height-32)` |
| `--ux4g-lh-36` | `var(--ux4g-line-height-36)` |
| `--ux4g-lh-44` | `var(--ux4g-line-height-44)` |
| `--ux4g-lh-52` | `var(--ux4g-line-height-52)` |
| `--ux4g-lh-72` | `var(--ux4g-line-height-72)` |
| `--ux4g-lh-80` | `var(--ux4g-line-height-80)` |
| `--ux4g-ta-center` | `var(--ux4g-text-align-center)` |
| `--ux4g-ta-end` | `var(--ux4g-text-align-end)` |
| `--ux4g-ta-start` | `var(--ux4g-text-align-start)` |
| `--ux4g-tt-capitalize` | `var(--ux4g-text-transform-capitalize)` |
| `--ux4g-tt-lowercase` | `var(--ux4g-text-transform-lowercase)` |
| `--ux4g-tt-uppercase` | `var(--ux4g-text-transform-uppercase)` |
| `--ux4g-tw-nowrap` | `var(--ux4g-text-nowrap)` |
| `--ux4g-tw-wrap` | `var(--ux4g-text-wrap)` |
| `--ux4g-wb-break` | `var(--ux4g-word-break)` |

## Elevation / shadow

Levels are `l0`–`l4`. There is **no** `--ux4g-shadow-sm/md/lg`.

| Token | Value |
|---|---|
| `--ux4g-shadow-focus-border` | `0 0 0 0.125rem var(--ux4g-border-color-primary-default)` |
| `--ux4g-shadow-focus-inset` | `inset 0 0 0 var(--ux4g-border-width-md) var(--ux4g-border-color-primary-strong)` |
| `--ux4g-shadow-focus-ring` | `0 0 0 0.125rem var(--ux4g-bg-neutral), 0 0 0 0.25rem var(--ux4g-bg-primary-strong)` |
| `--ux4g-shadow-l0` | `none` |
| `--ux4g-shadow-l1` | `0px 1px 2px 0px var(--ux4g-elevation-color-1), 0px 1px 2px 0px var(--ux4g-elevation-color-1)` |
| `--ux4g-shadow-l2` | `0px 4px 8px 0px var(--ux4g-elevation-color-2), 0px 1px 2px 0px var(--ux4g-elevation-color-1)` |
| `--ux4g-shadow-l3` | `0px 8px 16px 0px var(--ux4g-elevation-color-4), 0px 4px 8px 0px var(--ux4g-elevation-color-2)` |
| `--ux4g-shadow-l4` | `0px 16px 32px 0px var(--ux4g-elevation-color-6), 0px 8px 16px 0px var(--ux4g-elevation-color-4)` |

## Layout — breakpoints, containers, gutters

| Token | Value |
|---|---|
| `--ux4g-bp-2xl` | `87.5rem` |
| `--ux4g-bp-lg` | `62rem` |
| `--ux4g-bp-md` | `48rem` |
| `--ux4g-bp-sm` | `36rem` |
| `--ux4g-bp-xl` | `75rem` |
| `--ux4g-container-2xl` | `1320px` |
| `--ux4g-container-lg` | `960px` |
| `--ux4g-container-md` | `720px` |
| `--ux4g-container-sm` | `540px` |
| `--ux4g-container-xl` | `1140px` |
| `--ux4g-grid-column-gap` | `var(--ux4g-grid-gap)` |
| `--ux4g-grid-gap` | `var(--ux4g-space-5, 12px)` |
| `--ux4g-grid-row-gap` | `var(--ux4g-grid-gap)` |
| `--ux4g-gutter-x` | `var(--ux4g-space-5, 12px)` |
| `--ux4g-gutter-y` | `var(--ux4g-space-5, 12px)` |

## Z-index

| Token | Value |
|---|---|
| `--ux4g-z-0` | `0` |
| `--ux4g-z-1` | `1` |
| `--ux4g-z-2` | `2` |
| `--ux4g-z-3` | `3` |
| `--ux4g-z-index-dropdown` | `1000` |
| `--ux4g-z-index-fixed` | `1030` |
| `--ux4g-z-index-modal` | `1060` |
| `--ux4g-z-index-modal-backdrop` | `1050` |
| `--ux4g-z-index-offcanvas` | `1040` |
| `--ux4g-z-index-popover` | `1070` |
| `--ux4g-z-index-sticky` | `1020` |
| `--ux4g-z-index-toast` | `1090` |
| `--ux4g-z-index-tooltip` | `1080` |
| `--ux4g-z-n1` | `-1` |

## Border

| Token | Value |
|---|---|
| `--ux4g-border-color-error-default` | `var(--ux4g-color-red-300)` |
| `--ux4g-border-color-error-strong` | `var(--ux4g-color-red-600)` |
| `--ux4g-border-color-info-default` | `var(--ux4g-color-cyan-300)` |
| `--ux4g-border-color-info-strong` | `var(--ux4g-color-cyan-600)` |
| `--ux4g-border-color-neutral-active` | `var(--ux4g-color-neutral-400)` |
| `--ux4g-border-color-neutral-default` | `var(--ux4g-color-neutral-300)` |
| `--ux4g-border-color-neutral-elevated` | `var(--ux4g-color-neutral-0)` |
| `--ux4g-border-color-neutral-focus` | `var(--ux4g-color-neutral-600)` |
| `--ux4g-border-color-neutral-hover` | `var(--ux4g-color-neutral-300)` |
| `--ux4g-border-color-neutral-strong` | `var(--ux4g-color-neutral-500)` |
| `--ux4g-border-color-neutral-subtle` | `var(--ux4g-color-neutral-200)` |
| `--ux4g-border-color-primary-active` | `var(--ux4g-color-primary-800)` |
| `--ux4g-border-color-primary-default` | `var(--ux4g-color-primary-300)` |
| `--ux4g-border-color-primary-hover` | `var(--ux4g-color-primary-700)` |
| `--ux4g-border-color-primary-strong` | `var(--ux4g-color-primary-600)` |
| `--ux4g-border-color-secondary-default` | `var(--ux4g-color-secondary-300)` |
| `--ux4g-border-color-success-default` | `var(--ux4g-color-green-300)` |
| `--ux4g-border-color-success-strong` | `var(--ux4g-color-green-600)` |
| `--ux4g-border-color-tertiary-default` | `var(--ux4g-color-tertiary-300)` |
| `--ux4g-border-color-warning-default` | `var(--ux4g-color-orange-300)` |
| `--ux4g-border-color-warning-strong` | `var(--ux4g-color-orange-600)` |
| `--ux4g-border-width-lg` | `var(--ux4g-border-thicker)` |
| `--ux4g-border-width-md` | `var(--ux4g-border-thick)` |
| `--ux4g-border-width-none` | `var(--ux4g-border-none)` |
| `--ux4g-border-width-sm` | `var(--ux4g-border-thin)` |
| `--ux4g-border-width-xl` | `var(--ux4g-border-thickest)` |

## Background — semantic

| Token | Value |
|---|---|
| `--ux4g-bg-error` | `var(--ux4g-color-red-50)` |
| `--ux4g-bg-error-emphasis` | `var(--ux4g-color-red-300)` |
| `--ux4g-bg-error-soft` | `var(--ux4g-color-red-100)` |
| `--ux4g-bg-error-strong` | `var(--ux4g-color-red-600)` |
| `--ux4g-bg-error-strong-hover` | `var(--ux4g-color-red-700)` |
| `--ux4g-bg-error-stronger` | `var(--ux4g-color-red-800)` |
| `--ux4g-bg-error-subtle` | `var(--ux4g-color-red-200)` |
| `--ux4g-bg-info` | `var(--ux4g-color-cyan-50)` |
| `--ux4g-bg-info-emphasis` | `var(--ux4g-color-cyan-300)` |
| `--ux4g-bg-info-soft` | `var(--ux4g-color-cyan-100)` |
| `--ux4g-bg-info-strong` | `var(--ux4g-color-cyan-600)` |
| `--ux4g-bg-info-subtle` | `var(--ux4g-color-cyan-200)` |
| `--ux4g-bg-neutral` | `var(--ux4g-color-neutral-50)` |
| `--ux4g-bg-neutral-disabled` | `var(--ux4g-color-neutral-200)` |
| `--ux4g-bg-neutral-elevated` | `var(--ux4g-color-neutral-0)` |
| `--ux4g-bg-neutral-emphasis` | `var(--ux4g-color-neutral-300)` |
| `--ux4g-bg-neutral-soft` | `var(--ux4g-color-neutral-100)` |
| `--ux4g-bg-neutral-strong` | `var(--ux4g-color-neutral-600)` |
| `--ux4g-bg-neutral-stronger` | `var(--ux4g-color-neutral-900)` |
| `--ux4g-bg-neutral-subtle` | `var(--ux4g-color-neutral-200)` |
| `--ux4g-bg-overlay` | `rgba(23, 23, 23, 0.70)` |
| `--ux4g-bg-primary` | `var(--ux4g-color-primary-50)` |
| `--ux4g-bg-primary-emphasis` | `var(--ux4g-color-primary-300)` |
| `--ux4g-bg-primary-soft` | `var(--ux4g-color-primary-100)` |
| `--ux4g-bg-primary-strong` | `var(--ux4g-color-primary-600)` |
| `--ux4g-bg-primary-strong-hover` | `var(--ux4g-color-primary-700)` |
| `--ux4g-bg-primary-stronger` | `var(--ux4g-color-primary-800)` |
| `--ux4g-bg-primary-stronger-hover` | `var(--ux4g-color-primary-900)` |
| `--ux4g-bg-primary-subtle` | `var(--ux4g-color-primary-200)` |
| `--ux4g-bg-secondary` | `var(--ux4g-color-secondary-50)` |
| `--ux4g-bg-secondary-emphasis` | `var(--ux4g-color-secondary-300)` |
| `--ux4g-bg-secondary-soft` | `var(--ux4g-color-secondary-100)` |
| `--ux4g-bg-secondary-strong` | `var(--ux4g-color-secondary-600)` |
| `--ux4g-bg-secondary-subtle` | `var(--ux4g-color-secondary-200)` |
| `--ux4g-bg-success` | `var(--ux4g-color-green-50)` |
| `--ux4g-bg-success-emphasis` | `var(--ux4g-color-green-300)` |
| `--ux4g-bg-success-soft` | `var(--ux4g-color-green-100)` |
| `--ux4g-bg-success-strong` | `var(--ux4g-color-green-600)` |
| `--ux4g-bg-success-subtle` | `var(--ux4g-color-green-200)` |
| `--ux4g-bg-tertiary` | `var(--ux4g-color-tertiary-50)` |
| `--ux4g-bg-tertiary-emphasis` | `var(--ux4g-color-tertiary-300)` |
| `--ux4g-bg-tertiary-soft` | `var(--ux4g-color-tertiary-100)` |
| `--ux4g-bg-tertiary-strong` | `var(--ux4g-color-tertiary-600)` |
| `--ux4g-bg-tertiary-subtle` | `var(--ux4g-color-tertiary-200)` |
| `--ux4g-bg-warning` | `var(--ux4g-color-orange-50)` |
| `--ux4g-bg-warning-emphasis` | `var(--ux4g-color-orange-300)` |
| `--ux4g-bg-warning-soft` | `var(--ux4g-color-orange-100)` |
| `--ux4g-bg-warning-strong` | `var(--ux4g-color-orange-600)` |
| `--ux4g-bg-warning-subtle` | `var(--ux4g-color-orange-200)` |
| `--ux4g-bg-yellow-strong` | `var(--ux4g-color-yellow-600)` |

## Text colour — semantic

| Token | Value |
|---|---|
| `--ux4g-text-black` | `var(--ux4g-color-neutral-1000)` |
| `--ux4g-text-brand-primary-default` | `var(--ux4g-color-primary-600)` |
| `--ux4g-text-brand-secondary-default` | `var(--ux4g-color-secondary-600)` |
| `--ux4g-text-brand-tertiary-default` | `var(--ux4g-color-tertiary-600)` |
| `--ux4g-text-case-capitalize` | `var(--ux4g-text-transform-capitalize)` |
| `--ux4g-text-case-default` | `var(--ux4g-text-transform-none)` |
| `--ux4g-text-case-lower` | `var(--ux4g-text-transform-lowercase)` |
| `--ux4g-text-case-upper` | `var(--ux4g-text-transform-uppercase)` |
| `--ux4g-text-error-default` | `var(--ux4g-color-red-600)` |
| `--ux4g-text-info-default` | `var(--ux4g-color-cyan-600)` |
| `--ux4g-text-link-default-active` | `var(--ux4g-color-primary-800)` |
| `--ux4g-text-link-default-default` | `var(--ux4g-color-primary-600)` |
| `--ux4g-text-link-default-disabled` | `var(--ux4g-color-primary-400)` |
| `--ux4g-text-link-default-hover` | `var(--ux4g-color-primary-700)` |
| `--ux4g-text-link-default-inverse` | `var(--ux4g-color-primary-200)` |
| `--ux4g-text-link-default-visited` | `var(--ux4g-color-primary-800)` |
| `--ux4g-text-link-neutral-active` | `var(--ux4g-color-neutral-800)` |
| `--ux4g-text-link-neutral-default` | `var(--ux4g-color-neutral-600)` |
| `--ux4g-text-link-neutral-disabled` | `var(--ux4g-color-neutral-400)` |
| `--ux4g-text-link-neutral-hover` | `var(--ux4g-color-neutral-700)` |
| `--ux4g-text-link-neutral-inverse` | `var(--ux4g-color-neutral-200)` |
| `--ux4g-text-link-neutral-visited` | `var(--ux4g-color-neutral-800)` |
| `--ux4g-text-link-visited-active` | `var(--ux4g-color-primary-800)` |
| `--ux4g-text-link-visited-default` | `var(--ux4g-color-primary-600)` |
| `--ux4g-text-link-visited-hover` | `var(--ux4g-color-primary-700)` |
| `--ux4g-text-link-visited-inverse` | `var(--ux4g-color-neutral-200)` |
| `--ux4g-text-neutral-disabled` | `rgba(23, 23, 23, 0.25)` |
| `--ux4g-text-neutral-emphasis` | `var(--ux4g-color-neutral-300)` |
| `--ux4g-text-neutral-inverse` | `var(--ux4g-color-neutral-50)` |
| `--ux4g-text-neutral-primary` | `var(--ux4g-color-neutral-900)` |
| `--ux4g-text-neutral-secondary` | `var(--ux4g-color-neutral-700)` |
| `--ux4g-text-neutral-tertiary` | `var(--ux4g-color-neutral-500)` |
| `--ux4g-text-status-error` | `var(--ux4g-color-red-800)` |
| `--ux4g-text-status-info` | `var(--ux4g-color-cyan-800)` |
| `--ux4g-text-status-success` | `var(--ux4g-color-green-800)` |
| `--ux4g-text-status-warning` | `var(--ux4g-color-orange-800)` |
| `--ux4g-text-success-default` | `var(--ux4g-color-green-600)` |
| `--ux4g-text-warning-default` | `var(--ux4g-color-orange-600)` |
| `--ux4g-text-white` | `var(--ux4g-color-neutral-0)` |

## Icon colour — semantic

| Token | Value |
|---|---|
| `--ux4g-icon-neutral-inverse` | `var(--ux4g-color-neutral-50)` |
| `--ux4g-icon-status-error` | `var(--ux4g-color-red-600)` |
| `--ux4g-icon-status-info` | `var(--ux4g-color-cyan-600)` |
| `--ux4g-icon-status-success` | `var(--ux4g-color-green-600)` |
| `--ux4g-icon-status-warning` | `var(--ux4g-color-orange-600)` |

## Dark theme overrides

Applied via `data-theme="dark"` on `<html>`.

| Token | Value |
|---|---|
| `--ux4g-bg-neutral-inverse` | `var(--ux4g-color-neutral-50)` |
| `--ux4g-bg-neutral-none` | `transparent` |
| `--ux4g-elevation-color-0` | `rgba(0, 0, 0, 0)` |
| `--ux4g-elevation-color-1` | `rgba(0, 0, 0, 0.2)` |
| `--ux4g-elevation-color-2` | `rgba(0, 0, 0, 0.3)` |
| `--ux4g-elevation-color-4` | `rgba(0, 0, 0, 0.5)` |
| `--ux4g-elevation-color-6` | `rgba(0, 0, 0, 0.7)` |
| `--ux4g-text-link-disabled` | `var(--ux4g-color-neutral-300)` |
