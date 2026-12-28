# `0.9.5-rc06` → `0.9.5-rc07` Migration Summary

Verified delta from `v0.9.5-rc06` (`5c732e1181e5d7d1d19b36fcd1c93fdc6cc5014e`) to `v0.9.5-rc07` (`b461048b56b03983076a7c86d242410c8a1d3553`).
Bump Miuix module coordinates to `0.9.5-rc07`.

## Breaking & Signature Changes

- **`GlassShape` & `GlassDefaults` (`miuix-material`)** — [Effects & icons](effects-and-icons.md#material-and-edge-strokes):
  - Replaced `smoothing: Float = 1f` with `extension: Float = GlassDefaults.Extension` (`1.1f`, clamped `[1f, 2f]`); `GlassDefaults.Smoothing` → `GlassDefaults.Extension`.
  - `GlassShape.createOutline` now returns `Outline.Generic(Path)` when `extension > 1f` and corners extend. Added `GlassCapsule` and `rememberSquircleShape(shape)`.
- **`ColorPalette` (`miuix-ui`)**:
  - **Removed `indicatorRadius` parameter**; selection ring caps at `10.dp` and scales to swatch size. Default grid is 7 HSV rows + optional gray column.
- **`miuix-icons-symbol`** — [Effects & icons](effects-and-icons.md#icons):
  - Symbols grew `580 → 920` (+341 added, 1 modified `Flashlight`).
  - **Deleted**: `FingerprintFacePassword`.
  - **Renamed**: `BankCards` → `BankCardFill`, `BookmarkSelected` → `BookmarkFill`, `SelfieLine1` → `Selfie`, `WeatherForecastPlay` → `StartFill`.
- **Corner-derived bottom-bar insets (`NavigationBar.kt`, `GlassNavigationBar.kt`)** — [Bars, scroll & navigation](bars-scroll-and-navigation.md#navigationbar-and-floatingnavigationbar):
  - Replaced fixed `24.dp` minimum gap with screen corner radius `R`: `NavigationBar` uses `min(R × 0.25, 21.dp)` (`0.dp` if unknown); `FloatingNavigationBar` / `GlassNavigationBar` use `(R × 0.38).coerceIn(12.dp, 28.dp)` (fallback `21.dp`).

## New APIs & Behavior Changes

- **`Checkbox` (`miuix-ui`)**: added `Boolean` overload `Checkbox(checked, onCheckedChange, ...)`; tri-state `ToggleableState` overload stays for indeterminate.
- **`GlassActionBar` (`miuix-glass`)**: new floating contextual action capsule (`glassnavigationbar.md#glassactionbar`); supports `enterDelayMillis = 100L`.
- **Unified Glass dropdown entries**: `GlassDropdownPreference`, `GlassDropdownPopup`, and `GlassIconDropdownMenu` support `entry: DropdownEntry` / `entries: List<DropdownEntry>`, `collapseOnSelection`, and `onDismissFinished`; `GlassPopupItem(item: DropdownItem, onClick)` added.
- **`GlassSearchOverlay`**: added hoistable `queryState: TextFieldState` (still clears on `expanded` change; no `onSearch`); `ProgressiveBlurOverhang` now reuses `GlassTopAppBarDefaults.ProgressiveBlurOverhang` (`18.dp`).
- **`GlassTopAppBar` & `GlassBottomSheet`**: `GlassTopAppBar` added `showAlternateButtons` / `alternateNavigationIcon` / `alternateActions` and `ProgressiveBlurRadius = 20.dp`, `ProgressiveBlurOverhang = 18.dp`, `ProgressiveBlurRampDistance = 48.dp`. `GlassBottomSheet` tuned `ProgressiveBlurRadius` `32.dp → 20.dp` and `ProgressiveBlurOverhang` `24.dp → 18.dp`.
- **`GlassNavigationBar` & `GlassNavigationRail`**: nav bar added `capsuleMaxWidth`, `MaxItemWidth = 82.dp`, `MaxWidth = 344.dp`, `shape()`, dynamic-theme `primary` tint. Rail added `MinTopInset = 8.dp` and respects parent `windowInsetsPadding`.
- **Other defaults & fixes**: `NumberPickerDefaults.ItemHeight` `45.dp → 42.dp` (center-to-center spacing); `ProgressiveBlur` uses `1 - smoothstep(raw^curve)`; `miuix-nav` `commit` spring stiffness `146 → 300`; popup exit animations release touches; Flyme floating-window cutout fix; `SliderPreference` drops trailing `8.dp` when `showArrow = false`; `miuix-squircle` removed build-time `bakeSquircleSdf`; `Surface` uses supplied `shape` as-is.
- **Tooling**: Gradle `9.9.3 → 9.9.4`, `androidx-activity` `1.13.1`, `nucleus` `3.0.10`, removed unused `material3-window-size-class` (Kotlin `2.5.0`, CMP `1.13.0`, AGP `9.5.3`, JDK 21, `compileSdk` 37 minor 2 unchanged).

## Earlier Releases Jump Summary (`beta03`–`rc05` → `rc06`)

- **`rc05 → rc06`**: removed `onDraw` from `rememberLayerBackdrop` (use `backgroundColor`/`onDrawUnderlay`); `NavigationBarDefaults.ItemHeight` `64.dp → 56.dp`; `MiuixOverscrollEffect(clipToBounds)`; `GlassSearchOverlay` `headerBandFade()`; `GlassDialogButton`/`GlassPopupItem` squircle; `PagerGestureUtils` a11y semantics.
- **`rc04 → rc05`**: static `surfaceContainerHigh` updated; unified `TonalPalette` Monet mapping; removed duplicate `AddWithCircleBottom` (580 symbols); `GlassBottomSheetDefaults.ProgressiveBlurRampDistance` replaced by `GlassMotion.headerBandFade()`; opaque `GlassCard` fallback on light/Monet sheets.
- **`rc03 → rc04`**: Kotlin `2.5.0`, CMP `1.13.0`; `KeyboardMouseSharing` & `VerySusceptibleToCold` renames; clipped-backdrop bounds reset; `MiuixIndication(hoverAlpha)` `0.06f → 0.08f`.
- **`rc02 → rc03`**: `miuix-icons-symbol` replaced removed `miuix-icons` / `miuix-glass-icons` / `MiuixIcons.Basic`; MediaTek resume recreates `LayerBackdrop`; OriginOS `android.vivo_nightmode_support = false`; 4096 px tiling; Gradle `9.9.3`.
- **`rc01 → rc02`**: `GlassBottomSheet(progressiveBlur)` default **`true → false`** (`0.dp` `innerPadding` when `false`); `rememberListPopupLayoutInfo` made `internal`; `BandOverhang` `32.dp → 10.dp`; new `GlassScrollableTabRow`; `ScrollBar(interactive = true)`.
- **`beta03 → rc01`**: `GlassBottomSheet.content` takes `(PaddingValues) -> Unit`; `miuix-preference` `onDismissFinished` moved last; new `GlassCard`, `DialogMotion`/`SheetMotion`, and `miuix-nav` `NavTransitions.Expansion`.
