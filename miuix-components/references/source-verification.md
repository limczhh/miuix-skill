# Source Verification and Example Map

Use to verify Miuix declarations, closed internal constraints, runtime behavior, and standard `Demo`/`example/` patterns against pinned `0.9.5-rc06` source (`5c732e1181e5d7d1d19b36fcd1c93fdc6cc5014e`).

Contents: [verification gate](#api-verification-gate) · [evidence labels](#verification-labels) · [supporting source](#supporting-source-index) · [Example app](#example-app-map)

## API Verification Gate

1. **Route with local refs & Catalog**: Check `references/` and [Catalog](catalog.md) first to select high-level packaged wrappers, spot documented hard limits (e.g., `GlassSearchOverlay`), and look up exact `.kt`, `docs/demo/...`, and `example/...` paths.
2. **Read `.kt` source & demos**: Inspect the component's `.kt` declaration/implementation and `docs/demo/...` or `example/...` directly via **pinned GitHub Raw URL** or **local Miuix checkout (`git show v0.9.5-rc06:<path>`)** before writing unfamiliar components, `miuix-glass`/`miuix-nav`/`Overlay*` choreography, or custom adapters. Do not switch to unpinned `main`.
3. **Check 4 invariants**: Public module/package & source set -> exact overload parameters/defaults & closed internal state -> host/insets/lifecycle/back behavior -> compile affected target when available. If neither Raw URL nor a local checkout is reachable, report `API verification blocked` instead of guessing.

## Verification Labels

| Label | Meaning | Does NOT prove |
|---|---|---|
| `catalog-verified` | Maintained fact checked against pinned `rc06` doc/source | Unlisted params, custom target overrides, compilation, runtime |
| `target-source-verified` | Inspected in pinned `.kt` source / local checkout (or target local override) | Compilation or device behavior |
| `compile-verified` | Affected target compiled with the exact call | Visual/gesture/platform rendering |
| `runtime-verified` | Exercised on the target platform/runtime | Unexercised themes/screen sizes/platforms |
| `API verification blocked` | Source/artifact unreachable for an unverified symbol | That a guessed API exists |

## Supporting Source Index

`*Impl` does not imply `internal`; check declaration visibility. Common low-level source areas:

| Path | Public / Supporting Role |
|---|---|
| `miuix-ui/.../basic/Component.kt` | `BasicComponent` row base used by preference & menu rows |
| `miuix-ui/.../basic/SearchClearButton.kt` | Public search clear icon button (`SearchBar`, `GlassSearchOverlay`) |
| `miuix-ui/.../basic/Dropdown.kt`, `ListPopup.kt` | Public `DropdownImpl`, `SpinnerItemImpl`, `ListPopupContent`, `ListPopupColumn` (`rememberListPopupLayoutInfo` is `internal`) |
| `miuix-ui/.../basic/TopAppBar.kt`, `PullToRefresh.kt` | `TopAppBarLayout`, `TopAppBarState`, `PullToRefreshState` |
| `miuix-ui/.../overlay/`, `.../window/WindowComponentHost.kt` | Host wrappers, `WindowComponentFrame` / `LocalWindowComponentFrame` |
| `miuix-ui/.../layout/` | `DialogContentLayout.kt`, `DialogMotion.kt`, `BottomSheetContentLayout.kt` (exports `BottomSheetOverlayLayout`), `SheetMotion.kt`, `ListPopupLayout.kt`, `Cascading*` |
| `miuix-ui/.../utils/` | `MiuixPopupUtils.kt`, `WindowNavigationEventScope.kt`, `Overscroll.kt`, `OverscrollFactory.kt`, `PagerGestureUtils.kt`, `MiuixIndication.kt` |
| `miuix-blur/.../blur/`, `miuix-material/.../material/`, `miuix-squircle/.../squircle/` | Effect pipelines, shaders, caches (`internal/` subpackages are non-public) |
| `miuix-core/.../icon/MiuixIcons.kt`, `miuix-icons-symbol/.../symbol/` | `MiuixIcons.Symbol`, `Symbol`, `VariableSymbol`, `VariableSymbolPainter`, `rememberSymbolPainter`, `toImageVector` |
| `miuix-preference/.../popup/` | Lower-level dropdown popups/dialogs & `DropdownEntriesContent.kt` (internal) |
| `miuix-nav/.../nav/core/LocalNavTransitionScope.kt`, `.../nav/transition/NavTransitionSource.kt`, `NavTransitionAnchor.kt`, `.../nav/state/NavEntryViewModel.kt` | `LocalNavTransitionScope`, route-bound `navTransitionSource`, `NavTransitionCorners`, entry `SavedStateHandle`/ViewModel stores |

## Example App Map

`example/` demonstrates integrated composition (helpers are app-specific, **not** mandatory public Miuix APIs); `docs/demo/` provides minimal isolated calls:

| Path | Role |
|---|---|
| `docs/demo/src/commonMain/kotlin/<Component>Demo.kt` | Minimal single-component demo |
| `example/shared/src/commonMain/kotlin/App.kt`, `AppState.kt`, `ui/Theme.kt` | Root theme, state & cross-tree setup |
| `example/shared/src/commonMain/kotlin/AppContent.kt` | Adaptive shell (compact/wide nav, pager destinations) |
| `example/shared/src/commonMain/kotlin/navigation/Route.kt`, `Navigator.kt` | Typed route keys & single stack mutation owner |
| `example/shared/src/commonMain/kotlin/MainPage.kt`, `SettingsPage.kt`, `IconPage.kt` | Integrated pages (tabs, search, `ScrollBar`, `GlassIconDropdownMenu`, settings) |
| `example/shared/src/commonMain/kotlin/component/`, `utils/PageUtils.kt` | Example sections & app-specific adaptive/inset/scroll helpers |
