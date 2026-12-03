# `0.9.5-rc03` → `0.9.5-rc04` Migration Summary

Verified delta from `v0.9.5-rc03` (`9620ddbad3d8d23e25eb3bfc314545ba7bad595e`) to `v0.9.5-rc04` (`02da384033196e9e26cf1e2c663634e848383c5a`). Bump Miuix module coordinates to `0.9.5-rc04`.

## Toolchain, Publication & Symbol Renames

- **Toolchain & Compose Multiplatform (`gradle/libs.versions.toml`, `gradle.properties`, `miuix-*/build.gradle.kts`)** — [Setup & theme](setup-and-theme.md):
  - **Kotlin `2.5.0`** (up from `2.4.21`; enables `kotlin.math.TAU` across animation/color/nav math and removes legacy `@OptIn(ExperimentalWasmDsl::class)` on `wasmJs { browser() }`).
  - **Compose Multiplatform `1.13.0`** (up from `1.13.0-rc01`, and `jetbrains-compose-window-size = "1.13.0"`).
  - Library publishing sets `kotlin.publicationFormat=KOTLIN_ARCHIVE` in `gradle.properties`.
- **Duplicate-word Symbol renames (`miuix-icons-symbol`, `docs/guide/icons.md`)** — [Effects & icons](effects-and-icons.md#icons):
  - `KeyboardMouseSharing` (was `KeyboardMouseKeyboardMouseSharing`)
  - `VerySusceptibleToCold` (was `SusceptibleVerySusceptibleToCold`)
  - Total remains **581** built-in variable symbols under `top.yukonga.miuix.kmp.icon.symbol.*`.

## Backdrop, Glass & Indication Fixes

- **Clipped-backdrop blur bounds & Glass shader alignment (`miuix-blur`, `miuix-glass`)** — [Effects & icons](effects-and-icons.md#custom-blur-pipelines):
  - `DrawBackdropNode.clampBlurPaddingToBackdrop()` now runs during `progressiveRampActive` as well, and resets `maxPad*` back to `Float.POSITIVE_INFINITY` whenever `layerBlock != null`, `backdropCoordinates == null`, or coordinates detach/transform (preventing stale clamped bounds from sticking across frames).
  - Shared `backdropTextureSize` (`backdropPaddedExtent` + `(extent / scale).fastRoundToInt().fastCoerceAtLeast(1)`) aligns layer recording and shader sampling clamps (`createBlurEffect`, `createProgressiveBlurEffect`, `DrawBackdropNode`, exact `covered / next` downsample step scales).
  - `BackdropEffectScope` adds `@InternalGraphicsResourceApi` properties `backdropTextureOrigin: Offset` and `backdropInputTextureSize: IntSize`, used by `GlassUniforms.glassEffect` (`in_pad`, `in_maxCoord`) so Glass edge sampling stays aligned when backdrops clip at screen/container bounds.
- **`MiuixIndication` defaults centralized (`miuix-ui`)** — [Setup & theme](setup-and-theme.md#theme-controller-and-indication):
  - Standalone `MiuixIndication` default `hoverAlpha` changed from `0.06f` → **`0.08f`** (alongside `pressAlpha = 20f / 255f`, `focusAlpha = 0.08f`); both `MiuixTheme` overloads now obtain theme-luminance indication defaults (`pressAlpha = 36f/255f`, `hoverAlpha = 0.06f`, `focusAlpha = 0.12f` on dark backgrounds) via internal `rememberMiuixIndication(color, background)`.
- **Example app updates (reference only, non-library)**: `nucleus` `2.5.18` → `3.0.1` (`nucleus-window-runtime` replacing `nucleus-decorated-window-tao`), Desktop AppCDS (`AotMode.AppCdsAuto`) + macOS Metal / Windows Direct3D synchronous live resize JVM args, and Web `ComposeViewport(configure = { enableBrowserWindowInsets = true })` replacing manual CSS `--safe-area-inset-*` polling.

## Earlier Releases Jump Summary (`beta03` / `rc01` / `rc02` → `rc03`)

- **From `rc02 → rc03`**: `miuix-icons-symbol` replaced removed `miuix-icons` / `miuix-glass-icons` / `MiuixIcons.Basic` (`Symbol`, `rememberSymbolPainter`, `.toImageVector()`, `SymbolWeights`); MediaTek resume recreates `LayerBackdrop` (key derived state on returned `backdrop`); `DropdownDefaults.CheckIconSize` `20.dp` → `16.dp` & `ChevronSize` `10×16.dp` → `16×32.dp`; OriginOS forced-dark metadata (`android.vivo_nightmode_support = false`); `BackdropPipeline.requiresOffscreenCompositing` & 4096 px offscreen blur tiling; `NavTransitionAnchor` live theme colors; `GlassIconButton` press indication fix; `Gradle 9.9.3` & `material-color-utilities 6.1.0`.
- **From `rc01 → rc02`**: `GlassBottomSheet(progressiveBlur)` default switched `true` → `false` (`0.dp` `innerPadding` when `false`); `rememberListPopupLayoutInfo` became `internal`; `GlassTopAppBarDefaults.BandOverhang` `32.dp` → `10.dp` & `ProgressiveBlurRadius` `80.dp` → `32.dp`; new `GlassScrollableTabRow`; `rememberLayerBackdrop(backgroundColor, onDrawUnderlay)`; `ScrollBar(interactive = true)`; unified safe-area + host bounds across `Overlay*`/`Window*`/`GlassPopup`/`Tooltip`.
- **From `beta03 → rc01`**: `GlassBottomSheet.content` takes `(PaddingValues) -> Unit` (`InsideMargin = 12.dp, 0.dp`, `SheetMotion.Glass`, omits bottom stroke); `miuix-preference` popup/dialog `onDismissFinished` moved last; `BlurColors`/`DropdownEntry`/`DropdownItem` became `@Immutable` classes; new `GlassCard`, `DialogMotion`/`SheetMotion`, and `miuix-nav` `NavTransitions.Expansion`.
