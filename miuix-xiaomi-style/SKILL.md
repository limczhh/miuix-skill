---
name: miuix-xiaomi-style
description: "Unofficial Xiaomi system-app style preferences for designing, composing, reviewing, refactoring, or auditing Miuix Android pages and app shells (including tablets/foldables): screen ownership, visual hierarchy, `SmallTitle` + `Card` (`12.dp` rhythm), status-bar/insets handling, compact/wide adaptive navigation, `HorizontalPager` + `SelectionCoordinator`, `NavDisplay` route boundaries, settings/dependent controls/drafts/overlays, UI state/error/Snackbar, and scroll/refresh/overscroll coordination (including '普通页面', '设置页', '页面太乱', '状态栏延伸', '加底部悬浮导航', '代码规范检查'). Not an official Miuix or Xiaomi mandate. Leave exact symbol/import/API lookups and `0.9.5-rc07` contracts to `miuix-components`."
---

# Miuix Xiaomi Style

Android only (phones, tablets, foldables). `user requirements` always outrank this profile.
Design spec aimed at Xiaomi native-app feel: most rules derive from upstream `example`/`docs`; items marked `(Skill 选择)` are this Skill's own choices, not Miuix library mandates.

## Read 1 Skill or Both?

- **Compile error / single API** → **stop here**, use `miuix-components` only.
- **Audit / review existing UI** → **stop in this skill** (`workflows.md` + matching `rules/`); do not open `miuix-components`.
- **New / refactored page or shell** → read this skill for structure, then `miuix-components` for APIs & demos.

## Start Here

1. **Classify**: **Greenfield** (all rules), **Brownfield** (preserve host; mark `preserve / replace / add`), or **Mixed**.
2. **Open 1 row** below and **stop** — do not scan unrelated `references/` unless the demo falls short or fails to compile.
3. **Copy demo/example structure** and verify concrete symbols via `miuix-components`.

## Top 5 Layout Invariants

- **1 scroll owner + 1 `MiuixScrollBehavior`** per page; never attach `nestedScrollConnection` on both `PullToRefresh` and its list.
- **`SmallTitle` sits outside and before `Card`**; keep **`12.dp`** horizontal gutter and **`12.dp`** group gap (card bottom padding or `12.dp` `Spacer`, once).
- **Top bar background covers the status bar**; combine/consume safe `PaddingValues` once at the primary scroll boundary.
- **Bottom / floating nav switches peer pager pages** (`HorizontalPager`), never pushes to `NavDisplay`.
- **Keep popups composed with `show: Boolean`** — never wrap `Overlay*`/`Window*`/`Glass*` popups in `if (show)`.

## Direct Routes

| Task / Need | Open 1 file | Upstream demo / example (`v0.9.5-rc07`) |
|---|---|---|
| Standalone page, top bar status-bar extension, scroll/refresh conflict, grouped cards | [Layout patterns](references/layout-patterns.md) | `example/shared/.../SettingsPage.kt`, `docs/demo/.../TopAppBarDemo.kt` |
| Multi-tab app shell (`NavDisplay` + `HorizontalPager` + floating/bottom bar) | [App shell & navigation](references/app-shell-and-navigation.md) | `example/shared/.../AppContent.kt`, `docs/demo/.../NavigationBarDemo.kt` |
| Optional Glass adoption, backdrop recording, ordinary ↔ Glass coexistence | [Glass adoption](references/glass-adoption.md) | `example/shared/.../GlassPage.kt`, `docs/demo/.../GlassTopAppBarDemo.kt` |
| Decision order, ownership worksheet, Brownfield evolution, UI audit (`页面太乱`) | [Workflows](references/workflows.md) | — |
| Rules: scope/exceptions, theme, colors, typography, shapes, card metrics, i18n/a11y | [Design system rules](references/rules/design-system.md) | — |
| Rules: hosts, greenfield shell, top bars, routes/back, adaptive, tabs/pagers, insets, blur | [Page shell rules](references/rules/page-shell.md) | — |
| Rules: preference hierarchy, validation, search, popup lifetime, dialogs, sheets | [Settings & overlay rules](references/rules/settings-and-overlays.md) | — |
| Rules: state ownership, persistence, async, lazy lists/icons, Snackbar, motion, a11y | [State & performance rules](references/rules/state-and-performance.md) | — |

*(Shorthand paths expand as shown in `miuix-components/references/source-verification.md`.)*

## Delivery Check

- Reuse existing theme, route, state, inset, and host owners before adding wrappers.
- Verify concrete symbols, overloads, and Defaults via `miuix-components` (source-verified, never guessed).
- Report conformance, API verification, compilation, and runtime/visual checks separately.
