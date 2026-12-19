# `0.9.5-rc05` → `0.9.5-rc06` Migration Summary

Verified delta from `v0.9.5-rc05` (`a5e9370f2d553ff5c5c2c559df088a4312b0eced`) to `v0.9.5-rc06` (`5c732e1181e5d7d1d19b36fcd1c93fdc6cc5014e`).
Bump Miuix module coordinates to `0.9.5-rc06`.

## Breaking & Signature Changes

- **Removed `onDraw` from `rememberLayerBackdrop` (`LayerBackdrop.kt`)** — [Effects & icons](effects-and-icons.md#custom-blur-pipelines):
  - Migrate custom `onDraw` callers to `backgroundColor` (single-pass opaque fill) or `onDrawUnderlay` (blur-only underlay).
  - `LayerBackdrop` now automatically skips self-sampling on ancestor captures or active recordings.
- **Unified bottom-bar insets & item compaction (`NavigationBar.kt`, `GlassNavigationBar.kt`)** — [Bars, scroll & navigation](bars-scroll-and-navigation.md#navigationbar-and-floatingnavigationbar):
  - `NavigationBarDefaults.ItemHeight` changed **`64.dp` → `56.dp`**; `BottomPadding` (`8.dp`) caps compaction above bottom insets `> 24.dp`.
  - All bottom bars share `maxOf(24.dp, navBars.bottom, displayCutout.bottom, animatedCaptionBar.bottom)`. Audit manual bottom padding or fixed heights.
- **`MiuixOverscrollEffect(clipToBounds: Boolean)` (`OverscrollFactory.kt`)** — [Bars, scroll & navigation](bars-scroll-and-navigation.md#pulltorefresh-and-overscroll):
  - Default no-arg constructor keeps `clipToBounds = true`; pass `clipToBounds = false` on horizontal `LazyRow` to preserve cross-axis shadows.

## Enhancements & Fixes

- **`GlassSearchOverlay` progressive header fade (`GlassSearchOverlay.kt`)** — [Glass & blur](glass-and-blur.md#glass-search-and-text-input):
  - Header blur/gradient animates via `GlassMotion.headerBandFade()` when `scrollOffset() > 0.5f` instead of a linear ramp.
- **Squircle Glass actions & `GlassScrollableTabRow` edge shadows** — [Glass & blur](glass-and-blur.md#glass-bars-navigation-and-tabs):
  - `GlassDialogButton` uses `.squircleSurface(...)`; `GlassPopupItem` press highlight uses `.squircleClip(...)`.
  - `GlassScrollableTabRow` reserves horizontal shadow padding so edge tab shadows aren't clipped.
- **`PagerGestureUtils` accessibility semantics**: restores `pageLeft`/`pageRight` actions when `userScrollEnabled = false`.
- **Docs & build notes**: `glasstopappbar.md` clarified `expandable` + `scrollBehavior`; `TextField`/`GlassTextField` docs use `TextFieldState`.
- Tooling: `jetbrains-dokka` `2.3.1`, `nucleus` `3.0.4` (Kotlin `2.5.0`, CMP `1.13.0`, AGP `9.5.3`, Gradle `9.9.3`, 580 symbols).

## Earlier Releases Jump Summary (`beta03`–`rc04` → `rc05`)

- **`rc04 → rc05`**: static `surfaceContainerHigh` updated; unified `TonalPalette` Monet mapping; removed duplicate `AddWithCircleBottom` (580 symbols); `GlassBottomSheetDefaults.ProgressiveBlurRampDistance` replaced by `GlassMotion.headerBandFade()`; opaque `GlassCard` fallback on light/Monet sheets.
- **`rc03 → rc04`**: Kotlin `2.5.0`, CMP `1.13.0`; `KeyboardMouseSharing` & `VerySusceptibleToCold` renames; clipped-backdrop bounds reset; `MiuixIndication(hoverAlpha)` `0.06f → 0.08f`.
- **`rc02 → rc03`**: `miuix-icons-symbol` replaced removed `miuix-icons` / `miuix-glass-icons` / `MiuixIcons.Basic`; MediaTek resume recreates `LayerBackdrop`; OriginOS `android.vivo_nightmode_support = false`; 4096 px tiling; Gradle `9.9.3`.
- **`rc01 → rc02`**: `GlassBottomSheet(progressiveBlur)` default **`true → false`** (`0.dp` `innerPadding` when `false`); `rememberListPopupLayoutInfo` made `internal`; `BandOverhang` `32.dp → 10.dp`; new `GlassScrollableTabRow`; `ScrollBar(interactive = true)`.
- **`beta03 → rc01`**: `GlassBottomSheet.content` takes `(PaddingValues) -> Unit`; `miuix-preference` `onDismissFinished` moved last; new `GlassCard`, `DialogMotion`/`SheetMotion`, and `miuix-nav` `NavTransitions.Expansion`.
