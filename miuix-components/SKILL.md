---
name: miuix-components
description: "Use when implementing, migrating, debugging, or fixing compile errors in Miuix 0.9.5-rc08 Android Compose UI (including tablets/foldables): resolve `-android` modules, exact package imports (`top.yukonga.miuix.kmp.*`), `MiuixTheme` colors/textStyles, `Scaffold` & `Overlay*`/`Window*` hosts, Preference/Dropdown/Menu contracts, Blur/Glass/Squircle/`miuix-icons-symbol`/`miuix-nav` APIs, and Material 3 to Miuix parameter mismatches (e.g., `TextFieldState`, `Checkbox`, `ButtonDefaults`, `NavigationBarItem`). 适用场景：Miuix 组件选型、查 API/import、配依赖、修编译报错、Glass/Blur/图标/导航、RC08 迁移。Use `miuix-xiaomi-style` for page layout rules, spacing metrics, and ownership."
---

# Miuix Components

- **Platform**: **Android only** (phones, tablets, foldables); Desktop (`miuix-window`), iOS, JS, and Wasm are out of scope.
- **Pinned release**: **`0.9.5-rc08`**, tag `v0.9.5-rc08`, commit `14a5fe7c8f897f65f3041bc3348b19a1b7fc89cd` (use `miuix-xiaomi-style` for layout rules).
- **Guidebook role**: Point to demo/source/gotchas, not an API manual. **Stop reading** once the matched demo/trap table answers the task; do not open `miuix-xiaomi-style` or extra `references/` for compile fixes or single-API lookups.

## Direct Routes (Start Here)

Open **1** matching row; expand more only if the demo falls short or compilation fails:

| Task / Need | Open directly | Ready-to-copy Demo (`docs/demo/src/commonMain/kotlin/`) |
|---|---|---|
| Dependencies, Android API 24/33, `MiuixTheme`, `Scaffold`, colors | [Setup, theme & colors](references/setup-and-theme.md) | `ScaffoldDemo.kt`, `ColorPaletteDemo.kt` |
| Buttons, `TextField`, `Checkbox`, `Slider`, `SearchBar`, `*Preference`, `*DropdownMenu` | [Controls & menus](references/controls-and-menus.md) | `SwitchPreferenceDemo.kt`, `OverlayDropdownPreferenceDemo.kt`, `OverlayIconDropdownMenuDemo.kt`, `SearchBarDemo.kt` |
| `TopAppBar`, `PullToRefresh`, `overScroll*`, `ScrollBar`, `TabRow`, `Card`, `NavigationBar` | [Bars, scroll & navigation](references/bars-scroll-and-navigation.md) | `TopAppBarDemo.kt`, `PullToRefreshDemo.kt`, `TabRowDemo.kt`, `NavigationBarDemo.kt`, `CardDemo.kt` |
| `Overlay*` vs `Window*`, dialogs, sheets, `ListPopup` | [Overlays & windows](references/overlays-and-windows.md) | `OverlayDialogDemo.kt`, `OverlayBottomSheetDemo.kt`, `OverlayListPopupDemo.kt` |
| `miuix-glass` 23 components, `Backdrop`, blur fallbacks | [Glass & blur](references/glass-and-blur.md) | `GlassTopAppBarDemo.kt`, `GlassBottomSheetDemo.kt`, `GlassNavigationBarDemo.kt`, `GlassDialogDemo.kt` |
| Custom blur pipelines, `EdgeStroke`, `Squircle`, `miuix-icons-symbol` | [Effects & icons](references/effects-and-icons.md) | `IconDemo.kt` |
| `miuix-nav` route keys, `NavBackStack`, `NavDisplay`, transitions | [miuix-nav](references/miuix-nav.md) | `NavExpandDemo.kt` |
| `0.9.5-rc07` → `0.9.5-rc08` breaking changes & jump summary | [RC08 migration](references/rc08-migration.md) | — |
| Full component/module index, external imports, all 75 demo paths | [Catalog](references/catalog.md) | — |
| Source verification gate, path expansion, offline cache, Example map | [Source verification](references/source-verification.md) | `example/shared/src/commonMain/kotlin/SettingsPage.kt`, `MainPage.kt` |

## High-Frequency Material 3 Traps

| Common M3 mistake | `0.9.5-rc08` correct API |
|---|---|
| `MiuixTheme.typography` / `.colors` | `MiuixTheme.textStyles.<role>` / `MiuixTheme.colorScheme.<role>` |
| `if (show) OverlayDialog(...)` | Keep composed with `show: Boolean` so exit animations & `onDismissFinished` finish |
| `TextButtonDefaults` / `containerColor = ...` | `ButtonDefaults` owns both `Button` and `TextButton`; param is `color = ...` (`textButtonColorsPrimary()`) |
| `TextField(value, onValueChange, placeholder, isError)` | `TextField(state = rememberTextFieldState(), label = ...)` (no `placeholder`/`isError`/`supportingText`) |
| `Checkbox(checked, onCheckedChange)` (tri-state) | `Boolean` overload added in `rc07`; use `ToggleableState` + `onClick` for indeterminate |
| `Card(shape, elevation, border)` | `Card(cornerRadius, insideMargin)` |
| `leadingContent` / `trailingContent` on rows | `startAction` / `endActions` / `bottomAction` |
| `OverlayDropdownMenu(expanded = ...)` | Self-managed expanded state — pass `items` / `entry` (no `expanded` input) |
| `GlassTransformPopup` for icon menus | Prefer `GlassIconDropdownMenu`; see [Glass & blur](references/glass-and-blur.md) |
| `GlassSearchOverlay` for `onSearch`/wallpaper | Supports hoisted `queryState`, but no `onSearch`, opaque `surface`; see [Glass & blur](references/glass-and-blur.md#glass-search-and-text-input) |
| `NavigationBarItem(itemIcon = ...)` / raw Symbol | `icon: ImageVector` (pass cached `MiuixIcons.Symbol.<Name>.toImageVector()`) |
| `GlassTabRow(selectedTabIndex, onTabSelected)` | Glass tabs use `selectedIndex` / `onSelect`; ordinary `TabRow` uses `selectedTabIndex` / `onTabSelected` |
| Guessing `Icons.Default.Check` / `ArrowRight` / `Trash` | Add `miuix-icons-symbol` explicitly; exact names: `Ok`, `Next`, `Close`, `Sort`, `Delete`, `CallOutMenu` |

## Source Verification Channels

Before writing unfamiliar APIs, `miuix-glass`, `miuix-nav`, `Overlay*`/`Window*`, or custom callbacks, inspect pinned `v0.9.5-rc08` `.kt` source and demo/example in this order:
1. Local checkout: `git show v0.9.5-rc08:<path>`
2. GitHub Raw: `https://raw.githubusercontent.com/compose-miuix-ui/miuix/14a5fe7c8f897f65f3041bc3348b19a1b7fc89cd/<path>`
3. Offline Gradle/Maven `*-0.9.5-rc08-sources.jar` cache

See [Source verification](references/source-verification.md) for `<path>` expansion, cache paths, and evidence labels.
Do not guess unverified Material-style parameters or switch to unpinned `main`.

## Delivery Contract

- Confirm resolved `0.9.5-rc08` coordinate, source set, local substitutions, and host once.
- Deliver concrete code with non-obvious dependency, host, inset, and state decisions; label verification evidence honestly.
