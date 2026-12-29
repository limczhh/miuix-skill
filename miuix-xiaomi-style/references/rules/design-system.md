# Design System Rules

Shared visual specification and applicability contract for `references/rules/`. Exact Miuix symbols belong in `miuix-components`.

Contents: [scope](#scope-and-rule-strength) · [exceptions](#exceptions-and-conformance) · [topic routing](#required-topic-rules) · [components](#component-selection-and-defaults) · [theme](#theme-and-system-appearance) · [colors](#surface-and-color-roles) · [typography](#typography-roles) · [shapes](#shapes-and-clipping) · [groups](#grouped-content-cards) · [icons & tags](#icons-images-and-tags) · [language & a11y](#language-and-accessibility) · [customization](#when-customization-is-justified)

## Scope and Rule Strength

- **Greenfield** applies all relevant rules; **Brownfield** applies inside touched scope; **Mixed** follows existing shell.
- `MUST` / `DO NOT` and unqualified imperatives are mandatory when applicable; `SHOULD` / `prefer` recommend; `MAY` / `optional` choose.
- Only touch sections matching the task.

## Exceptions and Conformance

Deviations require a concrete basis: user requirement, coherent project convention, accessibility/platform constraint, or missing API.
Record rule, reason, and replacement behavior when non-obvious.
Separate conformance status (`satisfied` / `justified exception` / `unresolved`) from API lookup, compilation, and runtime checks.

## Required Topic Rules

| Task touches | Read matching sections in |
|---|---|
| Host, routes/back, bars, navigation, pager, insets, scroll/refresh, blur | [Page shell rules](page-shell.md) |
| Preferences, dependent controls, inputs, search, popups, dialogs, sheets | [Settings & overlay rules](settings-and-overlays.md) |
| State, persistence, async, lazy lists/icons, Snackbar, motion, permissions | [State & performance rules](state-and-performance.md) |
| Controls, theme, colors, typography, shapes, card metrics, icons/tags, a11y | Sections below |

## Component Selection and Defaults

- Use public Miuix components; **DO NOT** substitute Material/M3 widgets or rebuild supported controls from raw `clickable`.
- Compose `Row`, `Column`, `Box` remain standard arrangement primitives.
- Add an app wrapper only for real repeated layout, policy, state, or lifecycle contracts — never to rename a call.
- Omit visual arguments when stock rendering fits; customize only via verified `*Defaults` / color factories.

## Theme and System Appearance

- Wrap routed UI in **one** root `MiuixTheme`; remember `ThemeController` with all changing inputs (including `keyColor`).
- Observe theme preferences via lifecycle-matched listeners so existing bars/pages update dynamically.
- Enable edge-to-edge at the Android window boundary; derive system bar icon appearance from the **resolved app theme**.
- Match pre-Compose window background to avoid startup flash. Keep blur preference/support separate from color mode.

## Surface and Color Roles

- Use component `*Defaults`, `MiuixTheme.colorScheme`, or centralized semantic tokens — **DO NOT** scatter literal `Color(0x...)`.
- Pair container colors with matching `on*` roles; use disabled Defaults instead of arbitrary alpha; keep multicolor art untinted.
- Express error, selection, capability, and progress via text/shape/icon/semantics too — never color alone.

## Typography Roles

- Let Miuix components own standard typography; explicit text uses `MiuixTheme.textStyles` (see `miuix-components` for 14 role names).
- Titles name the setting/action; summaries explain effect, current value, or prerequisite — avoid repeating identical text.
- Truncated critical text must remain reachable (wrap, expand, detail view, or copy).

## Shapes and Clipping

- Preserve component-owned shapes; do not double-wrap stock components with redundant background/clip.
- Use squircles (`rememberSquircleShape(shape)` / `GlassCapsule`) for continuous-corner custom surfaces where appropriate; `Surface` uses its supplied `shape` as-is; keep `RoundedCornerShape` for blur masks, thumbnails, capsules.
- Background painting does not clip children — place clipping on the owning image/interaction boundary.

## Grouped Content Cards

- Labeled semantic group: `SmallTitle` **outside and immediately before** `Card` (no duplicate gap spacer).
- Keep visual spacing between groups consistently **`12.dp`** — assign once via `Card` `12.dp` bottom padding **or** `0.dp` + a `12.dp` `Spacer` (never both); horizontal gutter is **`12.dp`** (`MainPage.kt` `Card`, `CardDemo.kt`).
- Keep `insideMargin` separate from the `12.dp` gutter.
- Fixed small groups share one `Card`; dynamic collections use keyed lazy items/cards. Nested Cards need genuine containment distinction.

## Icons, Images, and Tags

- Use Miuix icons; secondary-page Back uses localized `contentDescription` and existing navigator.
- Standalone glyph actions use `IconButton`; top-bar icons: **`24.dp`** ordinary / **`28.dp`** Glass (`MainPage.kt` `Icon`).
- Provider/app rows: **`40.dp`** icon boxes with **`8.dp`** rounded thumbnails and placeholders (Skill 选择).
- Compact tags: **`10.dp`** H / **`6.dp`** V padding, optional **`16.dp`** icon, **`4.dp`** gap, press feedback only if interactive (Skill 选择).

## Language and Accessibility

- Route UI strings and meaningful accessibility labels through localization resources; resolve strings before `remember`.
- Keep storage keys, enums, and route IDs independent of display text; refresh locale-sensitive sorts.
- Preserve semantic roles, focus, touch targets, RTL, large font scales, and narrow/IME windows.
- Primary confirm uses primary button roles; destructive actions clarify scope + confirmation.

## When Customization Is Justified

Customize only for supplied brand targets, coherent app conventions, unmet requirements, platform/a11y constraints, or proven defects.
Verify target symbols with `miuix-components` and record justified deviations.
