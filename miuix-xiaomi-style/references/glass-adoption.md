# Glass Adoption and Migration Guide

Guide for new Glass surfaces or migrating/coexisting ordinary and Glass chrome.
Enforce [Blur and Glass rules](rules/page-shell.md#blur-and-glass) and verify APIs/fallbacks via `miuix-components`.

Contents: [migration scope](#choose-the-migration-scope) · [recording hierarchy](#background-recording-hierarchy) · [replacement map](#ordinary-to-glass-replacement-map) · [top-bar & overlay coexistence](#top-bar-linkage-and-overlay-adapters) · [policy & acceptance](#coexistence-policy-and-acceptance)

## Choose the Migration Scope

| Product intent | Smallest coherent scope |
|---|---|
| Keep ordinary look | Stay on `miuix-ui` / `miuix-preference` (Glass is optional) |
| Give only a dialog/sheet a Glass surface | Keep `OverlayDialog` / `OverlayBottomSheet` host + content; pass typed `surface` + `.Glass` `motion` |
| Upgrade page chrome | Adopt `GlassTopAppBar` / `GlassNavigationBar` / `GlassTabRow` / `GlassFloating*`, keeping route & scroll owners |
| Offer ordinary & Glass user theme modes | Resolve presentation policy above render branches; share all route, pager, scroll, and draft state |

Adding `miuix-glass` pulls blur transitively; Android `minSdk < 33` apps must handle the blur manifest override in `miuix-components`.

## Background Recording Hierarchy

```text
shell or page root
├── opaque recorded page content -> Modifier.layerBackdrop(backdrop)
├── Glass top / bottom / rail layer -> samples backdrop (outside recorded subtree)
└── popup host or root BoxScope popup -> samples scene, excluded from backdrop & scrim
```

- Always paint an opaque base **inside** the recorded layer (prefer `rememberLayerBackdrop(backgroundColor = ...)` so single-pass recording stays intact).
- To blur page bars **under** a dialog, record the page's inner `Scaffold` inside an outer popup-hosting `Scaffold` and mount the dialog on the outer host.
- `GlassSearchOverlay` records its own result list internally — pass result `scrollOffset` and keep its root outside the backdrop through exit.

## Ordinary to Glass Replacement Map

| Ordinary component | Glass candidate | Preserve & adapt notes (check exact params in `miuix-components`) |
|---|---|---|
| `TopAppBar` + blur wrapper | `GlassTopAppBar` | Same `MiuixScrollBehavior` & back/actions (`28.dp` top-bar button icons vs `24.dp` ordinary); remove ordinary blur wrapper; pass foreground safe insets via `contentModifier`; `expandable = false` for compact wide header |
| `NavigationBar` / `FloatingNavigationBar` | `GlassNavigationBar` / `GlassActionBar` | Same coordinator & `selectedIndex`; convert to `GlassNavigationItem`; corner-derived bottom gap (`GlassActionBar` for contextual actions) |
| `NavigationRail` | `GlassNavigationRail` | **Different overlay/morph layout** + `GlassNavigationRailState`: `MinTopInset = 8.dp`, respects parent `windowInsetsPadding`, coordinate clearance & title obstruction from `progress`, keep outside recording |
| `TabRow` / `TabRowWithContour` | `GlassTabRow` / `GlassScrollableTabRow` / `GlassSegmentedTabRow` | Share coordinator; watch param asymmetry & `surfaceAlpha = 0f` (`miuix-components/references/bars-scroll-and-navigation.md`) |
| `IconButton` | `GlassIconButton` | Inherits header context inside `GlassTopAppBar` and `GlassBottomSheet` headers; supply `backdrop` standalone; has NO `enabled` arg (use ordinary `IconButton` or semantic adapter if disabling needed) |
| `TextField` in Glass modal | `GlassTextField` | State-based `TextFieldState`; host keeps focus & validation |
| Full-screen search | `GlassSearchOverlay` (only if defaults fit) | Supports hoisted `queryState`, but no `onSearch` and opaque `surface` — see `miuix-components/references/glass-and-blur.md#glass-search-and-text-input` |
| `FloatingActionButton` / `Toolbar` | `GlassFloatingActionButton` / `Toolbar` | Same `Scaffold` slots; omit extra app rim/blur wrappers (`stroke` & `shadow` built in) |
| `OverlayDialog` | `motion = DialogMotion.Glass` + `glassDialogSurface`, or `GlassDialog` | Preserve show/draft/finished lifecycle; button row uses `GlassDialogButton(onClick, role = GlassDialogButtonRole.*)` |
| `OverlayBottomSheet` | `motion = SheetMotion.Glass` + `glassBottomSheetSurface`, or `GlassBottomSheet` | Defaults `progressiveBlur = false` (`0.dp` `innerPadding`); enable `true` to overlay header |
| `WindowDialog` / `WindowBottomSheet` | Keep Window or migrate explicitly | Glass wrappers are `Scaffold`-hosted, **not** Window replacements |
| `Card` in Glass sheet/dialog vs custom panel | `GlassCard` (in Glass overlays); `glassPanel` (custom sampled boxes) | `GlassCard` draws translucent fill without sampling; keep ordinary `Card` on normal pages |
| Anchored/cascading menus & Dropdown row | **`GlassIconDropdownMenu`** first; `GlassDropdownPreference` | Only drop to `GlassTransformPopup` + `GlassSecondaryPopup` for custom non-menu panels |
| Variable symbols | Optional `MiuixIcons.Symbol` | See `miuix-components/references/effects-and-icons.md` for render helpers & exact names |

## Top-Bar Linkage and Overlay Adapters

- **Header child material sync (`GlassTabRow` / pills in `bottomContent`)**: match `GlassTopAppBar`'s overlap threshold (`listState.canScrollBackward || (scrollBehavior?.state?.overscrollOffset ?: 0f) < -1f`; `GlassTopAppBar.kt` `contentScrolled`).
  Animate via `GlassMotion.topBarButtonFloat()` to drive child `surfaceAlpha`.
- **Host-preserving Overlay migration** (keep composed until `onDismissFinished`; see `miuix-components/references/overlays-and-windows.md`):

```kotlin
OverlayDialog(
    show = showDialog,
    onDismissRequest = closeWithoutSaving,
    onDismissFinished = finishDialogSession,
    dimColor = GlassDialogDefaults.ScrimColor,
    motion = if (useGlassSurface) DialogMotion.Glass else DialogMotion.Default,
    surface = if (useGlassSurface) glassDialogSurface(backdrop = sampling) else null,
) { editorContent() }
```

Use `OverlayBottomSheet(motion = SheetMotion.Glass, surface = glassBottomSheetSurface(sampling))` similarly (never pass generic `glassSurface` to Dialog/Sheet slots).

## Coexistence Policy and Acceptance

- Distinguish **presentation family** (ordinary vs Glass) from **effect capability** (runtime shader support + blur setting). Keep one canonical state/route/pager owner above both.
- **Latch active popup sessions**: Do not switch an open popup between Window and Overlay or recreate an active editor mid-session; apply style switches on reopen or after `onDismissFinished`.
- Remove obsolete ordinary blur wrappers once migrated (retain ordinary components only for active coexistence or fallback branches).
- **Verify**: both presentations, blur on/off on shader-capable devices, unsupported-API fallback, light/dark/Monet, compact/wide/RTL, scroll/rebound, cancel/reopen, and render checks.
