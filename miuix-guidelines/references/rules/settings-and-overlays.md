# Settings and Overlay Rules

Mandatory for dependent controls, forms, preferences, search, popups, dialogs, sheets, and reordering.
Exact host flags and signatures live in `miuix-components`.

Contents: [hierarchy & toggles](#settings-hierarchy-and-dependent-controls) · [preference contract](#preference-contract) · [inputs & validation](#inputs-and-validation) · [search](#search) · [popup lifetime](#popup-family-and-lifetime) · [dialogs](#dialogs-and-actions) · [sheets & reordering](#sheets-and-reordering) · [validation](#validation)

## Settings Hierarchy and Dependent Controls

- Group logically with `SmallTitle` + `Card` ([card gutters](design-system.md#grouped-content-cards)). Choose Preference types by interaction semantics.
- Keep dependent children **visible but disabled** when parent is off (preserve saved values); hide only when irrelevant/unsupported.
- Separate row-navigation taps from trailing-switch toggles (no double-fire); propagate `enabled` into custom slots.
- Keep `holdDownState` active during popup/drag until release.

## Preference Contract

- Share **1 canonical key, stored type, default, and legal range** across UI, persistence, restore/import, and consumers.
- Resolve scoped keys in a shared adapter; communicate required restarts rather than implying immediate apply.
- Observe external changes with lifecycle cleanup.

## Inputs and Validation

- Confirm-based editors use a separate **draft** per open session (cancel/back keeps saved data).
- Keep closing editors' content intact through exit animation; reinitialize on next open.
- Validate parsed numbers/bounds (empty, partial `-`/`.`, NaN/Infinity, overflow, range) consistently with storage policy.
- Show error guidance inline/visible and block invalid dismiss.
- Single-input dialogs remember `FocusRequester` and request focus + IME after attachment.

## Search

- Separate query, expand/collapse state, focus/IME, and results; clear/cancel/back operate on the same owner.
- Read animated top clearance in layout phase; count matches over visible filtered set while preserving hidden selections.
- Keep expanded search outside recorded Glass scenes, composed until collapse completes; Back/Escape closes active search.

## Popup Family and Lifetime

- Choose `Overlay*` (page-scoped under `Scaffold`) vs `Window*` (standalone/cross-page) by lifetime/host needs.
- Keep **1 explicit active-popup identity** (`ActiveOverlay?`); keep popup family/host stable until exit completes.
- Keep controlled `show = false` popups composed until exit finishes; guard `onDismissFinished` cleanups with session tokens.
- Ensure non-dismissible flows have explicit cancel/ack paths; return focus to triggers.
- Exact popup lifetime & host flags: see `miuix-components/references/overlays-and-windows.md`.

## Dialogs and Actions

- Horizontal two-action rows: **Cancel then Confirm**, equal weights (`Modifier.weight(1f)`).
- Gaps: **`20.dp`** ordinary dialogs (`DialogSection.kt:162`), **`12.dp`** `GlassDialogButton` rows (`GlassDialogDemo.kt:74`).
- Single-input dialog gap before actions: **`16.dp`** (`OverlayDialogDemo.kt:40`); two-field padding editor: **`12.dp`** / **`24.dp`** (Skill 选择).
- Bound long text/lists to usable window/IME height; prevent duplicate submits; remote suggestions must not overwrite manual input.
- State affected scope before destructive reset/clear; update visible state only after completion.

## Sheets and Reordering

- Bound sheet height to usable window height (account once for status/caption/cutout/IME insets); keep header actions visible.
- Default drag-list cap: **`420.dp`**, further clamped by remaining viewport (Skill 选择).
- Separate **draft order** and **selection set** using stable entity keys; preserve ≥1 selection invariants.
- Arbitrate drag-handle reorder vs sheet `enableNestedScroll` dismissal; preserve drag haptics & `holdDownState`.

## Validation

Test parent-off/child-disabled, row vs switch taps, reopen draft reset, invalid numbers, cancel/back/outside dismiss, short/IME windows, search cancel, and reorder + filter continuity.
