# `0.9.5-rc02` → `0.9.5-rc03` Migration Summary

Verified delta from `v0.9.5-rc02` (`e636bd6c07f14d588fe084f0c3a5b57eafe20230`) to `v0.9.5-rc03` (`9620ddbad3d8d23e25eb3bfc314545ba7bad595e`). Bump Miuix module coordinates to `0.9.5-rc03` (`rc03` updates Gradle wrapper to `9.9.3` and `material-color-utilities` to `6.1.0`; `miuix-material` exports `androidx.lifecycle.runtime`).

## Breaking & Module Changes

- **Variable Symbol icon system replaces legacy icon modules (`miuix-icons-symbol`)** — [Effects & icons](effects-and-icons.md#icons):
  - **Removed**: `miuix-icons`, `miuix-glass-icons`, `MiuixIcons.Basic` (previously in `miuix-ui`), and `MiuixIcons.Light` / `.Normal` / `.Regular` / `.Medium` / `.Demibold` / `.Glass`.
  - **Replacement**: Add `top.yukonga.miuix.kmp:miuix-icons-symbol:0.9.5-rc03` (`miuix-icons-symbol-android` for Android; `miuix-ui`/`miuix-preference`/`miuix-glass` use `implementation` internally so apps referencing symbols must declare it explicitly).
  - **APIs**: Import symbols from `top.yukonga.miuix.kmp.icon.symbol.*` via `MiuixIcons.Symbol.<Name>` and render with `Symbol(...)`, `Icon(painter = rememberSymbolPainter(...), ...)`, or cached `.toImageVector()` (`top.yukonga.miuix.kmp.symbol.*`, supporting continuous `SymbolWeights` `150f..700f`). Common renames: `Ok` (was `Check`), `Next` (was `ArrowRight`), `Close1`/`Close2`/`Close3` (was `Close`), `Sort1`/`Sort2` (was `Sort`), `CallOutMenu` (was `ArrowUpDown`), `SearchBoxClear` (was `SearchCleanup`).
- **MediaTek resume layer recreation (`rememberLayerBackdrop`)** — [Effects & icons](effects-and-icons.md#custom-blur-pipelines):
  - On Xiaomi MediaTek devices, `rememberLayerBackdrop()` recreates its default capture `GraphicsLayer` on resume, returning a **new `LayerBackdrop`** instance — key objects derived from it on the returned backdrop instead of an unkeyed `remember`.
- **`DropdownDefaults` & preference chevron sizing (`miuix-ui`, `miuix-preference`)**:
  - `DropdownDefaults.CheckIconSize` changed from `20.dp` → **`16.dp`**; `ChevronSize` changed from `10.dp × 16.dp` → **`16.dp × 32.dp`**; built-in chevrons/dropdown arrows use `SymbolWeights.Light`.

## Enhancements & Fixes

- **`BackdropPipeline.requiresOffscreenCompositing` & oversized blur tiling (`miuix-blur`, `miuix-glass`)**:
  - `BackdropPipeline` adds `val requiresOffscreenCompositing: Boolean get() = true` alongside its size-dependent override (`false` allows `CompositingStrategy.Auto` direct drawing when `drawFront` is empty and `contentBlendMode == BlendMode.SrcOver`). Offscreen blur textures cap at `4096` px (`MAX_OFFSCREEN_PX`) with culled tile drawing; progressive blur draws clip to visible band bounds (`GlassTopAppBar` progressive band uses `curve = 0.6f`).
- **OriginOS forced-dark adaptation (`docs/guide/theme.md`, `miuix-material`, `miuix-icons-symbol`)** — [Setup & theme](setup-and-theme.md#theme-controller-and-indication):
  - Android system apps with light + dark themes should add `<meta-data android:name="android.vivo_nightmode_support" android:value="false" />` under `<application>` in `AndroidManifest.xml`; `VariableSymbolPainter` and `RuntimeShader` also carry vivo/OriginOS guards.
- **`miuix-nav` live Expansion source colors (`miuix-nav`)** — [miuix-nav](miuix-nav.md#transitions-expansion-and-back-gestures):
  - `NavTransitionAnchor` reads live `cornerRadius`, `containerColor`, and `corners` from `NavTransitionSource` so source card/item colors stay synchronized across theme switches while covered/popping.
- **`GlassIconButton` & `GlassTransformPopup` fixes (`miuix-glass`)** — [Glass & blur](glass-and-blur.md#glass-actions-and-cards):
  - `GlassIconButton` forwards `interactionSource` to `GlassSurface` (restoring press indication); `GlassPopupAnchorValueNode` adds `4.dp` fade blur + `LayerOutsets`; `GlassSearchOverlay` defaults `searchIcon`/`closeIcon` via `.toImageVector()`.

## Earlier Releases Jump Summary (`rc01` / `beta03` → `rc02`)

- **From `rc01 → rc02`**: `GlassBottomSheet(progressiveBlur)` default switched `true` → `false` (`0.dp` `innerPadding` when `false`); `rememberListPopupLayoutInfo` became `internal`; `GlassTopAppBarDefaults.BandOverhang` `32.dp` → `10.dp` & `ProgressiveBlurRadius` `80.dp` → `32.dp`; new `GlassScrollableTabRow`; `rememberLayerBackdrop(backgroundColor, onDrawUnderlay)`; `ScrollBar(interactive = true)`; unified safe-area + host bounds across `Overlay*`/`Window*`/`GlassPopup`/`Tooltip`.
- **From `beta03 → rc01`**: `GlassBottomSheet.content` takes `(PaddingValues) -> Unit` (`InsideMargin = 12.dp, 0.dp`, `SheetMotion.Glass`, omits bottom stroke); `miuix-preference` popup/dialog `onDismissFinished` moved last; `BlurColors`/`DropdownEntry`/`DropdownItem` became `@Immutable` classes; new `GlassCard`, `DialogMotion`/`SheetMotion`, and `miuix-nav` `NavTransitions.Expansion`.
