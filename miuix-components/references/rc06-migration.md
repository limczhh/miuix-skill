# `0.9.5-rc05` → `0.9.5-rc06` Migration Summary

Verified delta from `v0.9.5-rc05` (`a5e9370f2d553ff5c5c2c559df088a4312b0eced`) to `v0.9.5-rc06` (`5c732e1181e5d7d1d19b36fcd1c93fdc6cc5014e`). Bump Miuix module coordinates to `0.9.5-rc06`.

## Breaking & Signature Changes

- **Removed `onDraw` from `rememberLayerBackdrop` + automatic self-sampling protection (`LayerBackdrop.kt`, `docs/guide/blur.md`)** — [Effects & icons](effects-and-icons.md#custom-blur-pipelines):
  - `rememberLayerBackdrop(graphicsLayer, backgroundColor = Color.Unspecified, onDrawUnderlay = null)` removed the `onDraw: ContentDrawScope.() -> Unit` parameter. Migrate any custom `onDraw` backdrop callers to `backgroundColor` (single-pass opaque fill) or `onDrawUnderlay` (blur-only underlay composite).
  - `LayerBackdrop` now detects ancestor captures (`BackdropCaptureObserver`) and actively recording layers (`activeBackdropRecordings`) and automatically skips self-sampling (printing a one-time diagnostic warning), while `LayerBackdropNode.invalidateBackdropDescendants()` guards against detached nodes.
- **Unified `NavigationBar` / `FloatingNavigationBar` / `GlassNavigationBar` bottom insets & item compaction (`NavigationBar.kt`, `NavigationBarInsets.kt`, `GlassNavigationBar.kt`, `docs/components/basic/navigationbar.md`)** — [Bars, scroll & navigation](bars-scroll-and-navigation.md#navigationbar-and-floatingnavigationbar):
  - **`NavigationBarDefaults.ItemHeight`** changed from `64.dp` → **`56.dp`** (baseline item height); **`NavigationBarDefaults.BottomPadding`** (`8.dp`) now defines the maximum height compaction applied to fixed-height `NavigationBarItem` rows above bottom insets exceeding `24.dp` (via `LocalNavigationBarItemCompaction` + `.heightIn(min = itemHeight)`).
  - `NavigationBar`, `FloatingNavigationBar`, and `GlassNavigationBar` now share one bottom-inset calculation (`maxOf(24.dp, navigationBars.bottom, displayCutout.bottom, animatedCaptionBar.bottom)`). Audit any custom fixed bar-height assumptions or extra manual bottom padding.
- **`MiuixOverscrollEffect(clipToBounds: Boolean)` constructor (`OverscrollFactory.kt`, `docs/guide/utils.md`)** — [Bars, scroll & navigation](bars-scroll-and-navigation.md#pulltorefresh-and-overscroll):
  - Added primary constructor `MiuixOverscrollEffect(clipToBounds: Boolean)` (no-arg constructor still defaults to `clipToBounds = true`). Pass `overscrollEffect = remember { MiuixOverscrollEffect(clipToBounds = false) }` on horizontal carousels / `LazyRow` to preserve cross-axis shadows while Compose still clips along the scroll axis.

## Enhancements & Fixes

- **`GlassSearchOverlay` progressive header fade (`GlassSearchOverlay.kt`, `docs/components/glass/glasssearchoverlay.md`)** — [Glass & blur](glass-and-blur.md#glass-search-and-text-input):
  - Progressive header blur/gradient now animates via `GlassMotion.headerBandFade()` triggered when `scrollOffset() > 0.5f` instead of a linear scroll-distance ramp, fixing short-scroll blur fade. (Its three closed constraints remain unchanged: internal `rememberTextFieldState()`, hardcoded `ImeAction.Done` without `onSearch`, and opaque full-screen `colors.surface`.)
- **Smooth squircle corners on Glass actions & edge shadows on `GlassScrollableTabRow` (`GlassDialogButton.kt`, `GlassPopup.kt`, `GlassTabRow.kt`)** — [Glass & blur](glass-and-blur.md#glass-bars-navigation-and-tabs):
  - `GlassDialogButton` now uses `.squircleSurface(...)` and `GlassPopupItem` press highlight uses `.squircleClip(...)` instead of `RoundedCornerShape`.
  - `GlassScrollableTabRow` reserves horizontal shadow padding alongside vertical shadow padding so edge tab shadows are not clipped by `horizontalScroll`.
- **`PagerGestureUtils` accessibility semantics (`PagerGestureUtils.kt`)** — [Bars, scroll & navigation](bars-scroll-and-navigation.md#tabrow-and-pager):
  - `PagerPageGestureNode` now implements `SemanticsModifierNode`, restoring `pageLeft` / `pageRight` accessibility paging actions when `userScrollEnabled = false`.
- **Docs & build notes**: `docs/components/glass/glasstopappbar.md` clarified `expandable` + `scrollBehavior` band behavior; `TextField` / `GlassTextField` docs migrated to `TextFieldState` examples; `jetbrains-dokka` `2.3.0` → `2.3.1`, `nucleus` `3.0.3` → `3.0.4` (Kotlin `2.5.0`, Compose Multiplatform `1.13.0`, AGP `9.5.3`, Gradle `9.9.3`, and 580 symbols unchanged).

## Earlier Releases Jump Summary (`beta03` / `rc01` / `rc02` / `rc03` / `rc04` → `rc05`)

- **From `rc04 → rc05`**: KMP `.kar.xz` publications require unsuffixed coordinates (remove `-iosarm64`/`-js`/`-wasm-js` suffixes; standalone JVM uses `-desktop`); static `surfaceContainerHigh` updated (`#FFF0F0F0` light / `#FF292929` dark); unified `TonalPalette` Monet mapping + live Android `theme_customization_overlay_packages` observer; removed duplicate `AddWithCircleBottom` symbol (580 symbols); removed `GlassBottomSheetDefaults.ProgressiveBlurRampDistance` in favor of `GlassMotion.headerBandFade()`; `BottomSheetDefaults.backgroundColor()` / `GlassCard` opaque fallback on light/Monet sheets; centered `DialogMotion.Glass` aligned with `DialogMotion.Default`.
- **From `rc03 → rc04`**: Kotlin `2.5.0`, Compose Multiplatform `1.13.0`; `KeyboardMouseSharing` & `VerySusceptibleToCold` symbol renames; clipped-backdrop bounds reset (`backdropTextureOrigin`, `backdropInputTextureSize`); standalone `MiuixIndication(hoverAlpha)` `0.06f` → `0.08f`.
- **From `rc02 → rc03`**: `miuix-icons-symbol` replaced removed `miuix-icons` / `miuix-glass-icons` / `MiuixIcons.Basic`; MediaTek resume recreates `LayerBackdrop` (key derived state on returned `backdrop`); `DropdownDefaults` icon sizes updated; OriginOS `android.vivo_nightmode_support = false`; `BackdropPipeline.requiresOffscreenCompositing` & 4096 px tiling; `NavTransitionAnchor` live theme colors; `Gradle 9.9.3`.
- **From `rc01 → rc02`**: `GlassBottomSheet(progressiveBlur)` default switched `true` → `false` (`0.dp` `innerPadding` when `false`); `rememberListPopupLayoutInfo` became `internal`; `GlassTopAppBarDefaults.BandOverhang` `32.dp` → `10.dp` & `ProgressiveBlurRadius` `80.dp` → `32.dp`; new `GlassScrollableTabRow`; `rememberLayerBackdrop(backgroundColor, onDrawUnderlay)`; `ScrollBar(interactive = true)`.
- **From `beta03 → rc01`**: `GlassBottomSheet.content` takes `(PaddingValues) -> Unit`; `miuix-preference` `onDismissFinished` moved last; `BlurColors`/`DropdownEntry`/`DropdownItem` became `@Immutable`; new `GlassCard`, `DialogMotion`/`SheetMotion`, and `miuix-nav` `NavTransitions.Expansion`.
