# Source Verification and Example Map

Verify Miuix declarations, closed constraints, and `Demo`/`example/` patterns against pinned `0.9.5-rc06` (`5c732e1181e5d7d1d19b36fcd1c93fdc6cc5014e`).

Contents: [verification gate](#api-verification-gate) · [path expansion](#shorthand-path-expansion) · [evidence labels](#verification-labels) · [supporting source](#supporting-source-index) · [Example app](#example-app-map)

## API Verification Gate

1. **Route via `references/` & [Catalog](catalog.md)** to pick high-level wrappers and locate exact `.kt`, `docs/demo/`, and `example/` paths.
2. **Read `.kt` source & demos** via local checkout (`git show v0.9.5-rc06:<path>`) or pinned GitHub Raw URL before writing unfamiliar APIs. Do not switch to unpinned `main`.
3. **Offline fallback**: inspect cached `*-0.9.5-rc06-sources.jar` under:
   - Gradle: `~/.gradle/caches/modules-2/files-2.1/top.yukonga.miuix.kmp/` (Windows: `%USERPROFILE%\.gradle\caches\modules-2\files-2.1\top.yukonga.miuix.kmp\`)
   - Maven: `~/.m2/repository/top/yukonga/miuix/kmp/`
4. **Check 4 invariants**: module/package -> exact overload & closed state -> host/insets/lifecycle/back -> compile target. If unreachable, mark `API verification blocked`.

## Shorthand Path Expansion

Expand shorthand paths before fetching:
- `<module>/.../<Rest>.kt` → `<module>/src/commonMain/kotlin/top/yukonga/miuix/kmp/<Rest>.kt` (Android actuals: `src/androidMain/...`)
- `docs/demo/<File>.kt` → `docs/demo/src/commonMain/kotlin/<File>.kt`; bare `glass*.md` → `docs/components/glass/glass*.md`
- `example/shared/.../<Rest>.kt` → `example/shared/src/commonMain/kotlin/<Rest>.kt` (no `top/yukonga/...` dir)

## Verification Labels

| Label | Meaning | Does NOT prove |
|---|---|---|
| `catalog-verified` | Checked against pinned `rc06` doc/source | Unlisted params, overrides, compilation, runtime |
| `target-source-verified` | Inspected in pinned `.kt` source / local checkout / `-sources.jar` | Compilation or device behavior |
| `compile-verified` | Affected target compiled with exact call | Visual/gesture/platform rendering |
| `runtime-verified` | Exercised on target platform/runtime | Unexercised themes/sizes |
| `API verification blocked` | Source/artifact unreachable | That a guessed API exists |

## Supporting Source Index

`*Impl` does not imply `internal`; check declaration visibility.

| Path | Public / Supporting Role |
|---|---|
| `miuix-ui/.../basic/Component.kt` | `BasicComponent` row base |
| `miuix-ui/.../basic/SearchClearButton.kt` | Public search clear icon button |
| `miuix-ui/.../basic/Dropdown.kt`, `ListPopup.kt` | `DropdownImpl`, `SpinnerItemImpl`, `ListPopupContent`, `ListPopupColumn` |
| `miuix-ui/.../basic/TopAppBar.kt`, `PullToRefresh.kt` | `TopAppBarLayout`, `TopAppBarState`, `PullToRefreshState` |
| `miuix-ui/.../overlay/`, `.../window/WindowComponentHost.kt` | Host wrappers, `WindowComponentFrame`, `LocalWindowComponentFrame` |
| `miuix-ui/.../layout/` | `DialogContentLayout`, `DialogMotion`, `BottomSheetContentLayout`, `SheetMotion`, `ListPopupLayout` |
| `miuix-ui/.../utils/` | `MiuixPopupUtils`, `WindowNavigationEventScope`, `Overscroll`, `OverscrollFactory`, `PagerGestureUtils` |
| `miuix-blur/.../blur/`, `miuix-material/.../material/`, `miuix-squircle/.../squircle/` | Effect pipelines, shaders, caches (`internal/` non-public) |
| `miuix-core/.../icon/MiuixIcons.kt`, `miuix-icons-symbol/.../symbol/` | `MiuixIcons.Symbol`, `Symbol`, `rememberSymbolPainter`, `toImageVector` |
| `miuix-preference/.../popup/` | Lower-level dropdown popups/dialogs |
| `miuix-nav/.../nav/` | `LocalNavTransitionScope`, `navTransitionSource`, `NavTransitionCorners`, `NavEntryViewModel` |

## Example App Map

`example/` shows integrated pages (helpers are app-specific); `docs/demo/` shows minimal isolated calls:

| Path | Role |
|---|---|
| `docs/demo/src/commonMain/kotlin/<Component>Demo.kt` | Minimal single-component demo (74 files) |
| `example/shared/src/commonMain/kotlin/App.kt`, `AppState.kt`, `ui/Theme.kt` | Root theme, state & cross-tree setup |
| `example/shared/src/commonMain/kotlin/AppContent.kt` | Adaptive shell (compact/wide nav, pager) |
| `example/shared/src/commonMain/kotlin/navigation/Route.kt`, `Navigator.kt` | Typed route keys & navigator |
| `example/shared/src/commonMain/kotlin/MainPage.kt`, `SettingsPage.kt`, `IconPage.kt` | Integrated pages (tabs, search, `ScrollBar`, settings) |
| `example/shared/src/commonMain/kotlin/component/`, `utils/PageUtils.kt` | Sections & app-specific adaptive/inset/scroll helpers |
