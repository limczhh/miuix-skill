# Custom Blur, Material, Squircle, and Variable Symbols

Guidebook for `miuix-icons-symbol`, `miuix-blur`, `miuix-material`, and `miuix-squircle` at `0.9.5-rc08`.
Inspect pinned `.kt` source and `docs/guide/` for full parameter lists.

Contents: [Icons](#icons) · [Custom blur pipelines](#custom-blur-pipelines) · [Material & edge strokes](#material-and-edge-strokes) · [Squircle](#squircle)

## Icons

Guide: `docs/guide/icons.md` · Demo: `docs/demo/src/commonMain/kotlin/IconDemo.kt` · Source: `miuix-icons-symbol/.../icon/symbol/`.

- **Explicit dependency**: add `top.yukonga.miuix.kmp:miuix-icons-symbol-android:0.9.5-rc08` when app code imports `MiuixIcons.Symbol.*` (`miuix-ui` does not re-export it via `api`).
- Import `top.yukonga.miuix.kmp.icon.MiuixIcons` + per-symbol `top.yukonga.miuix.kmp.icon.symbol.<Name>` (920 symbols, DCE-friendly).
- **Do NOT guess Material names** — these do **not** exist in `v0.9.5-rc08`:
  - `Warning`, `Alert`, `Success`, `Check`, `Upload`, `Heart`, `Favorite`, `Done`, `Trash`, `List`, `Grid`, `Calendar` (use `Calendar1`..`Calendar31`), `Person`, `User`, `Account`, `Bell`.
  - Use verified equivalents (`Ok`, `Next`, `Close`/`CloseSquare`, `Sort`/`SwapVertical`, `CallOutMenu`, `Home`/`HomeFill`, `Error`/`ErrorBold`, `Star`/`StarFill`, `Clock`/`ClockFill`, `Delete`, `Favorites`, `ListView`, `GridView`, `UploadCloud`, `SearchBoxClear`, `Notifications`).
  - Check any unlisted name directly in `docs/guide/icons.md` or `miuix-icons-symbol/.../icon/symbol/`.
- **Three rendering paths** (`top.yukonga.miuix.kmp.symbol`; weights via `SymbolWeights.*`):
  - `Symbol(symbol, contentDescription, weight, tint)`: when `tint == Color.Unspecified`, monochrome symbols default to **`Color.Black`** — pass `MiuixTheme.colorScheme.*` or use `Icon`.
  - `Icon(painter = rememberSymbolPainter(MiuixIcons.Symbol.<Name>, weight, defaultSize), ...)`: inherits `LocalContentColor` & `alpha`, reuses a `Path`, isolates OriginOS forced-dark filters.
  - `symbol.toImageVector(weight, defaultSize)`: cache via `remember`/`lazy` for `ImageVector`-only APIs (`Navigation*Item`, `GlassNavigationItem`, `GlassPopupItem`, `GlassSearchOverlay`).

```kotlin
// 1) Direct Symbol (pass tint explicitly for monochrome symbols)
Symbol(MiuixIcons.Symbol.Search, contentDescription = "Search", weight = SymbolWeights.Medium, tint = MiuixTheme.colorScheme.onBackground)

// 2) Miuix Icon via rememberSymbolPainter (inherits LocalContentColor)
Icon(painter = rememberSymbolPainter(MiuixIcons.Symbol.Search, weight = 420f), contentDescription = "Search")

// 3) Cached ImageVector for Navigation* / Glass* APIs
val searchVector = remember { MiuixIcons.Symbol.Search.toImageVector(weight = SymbolWeights.Regular) }
```

- Wrap clickable icons in `IconButton` (40 dp target; do not put `.clickable` on `Icon`/`Symbol`). Pass `contentDescription = null` for decorative glyphs beside text.

## Custom Blur Pipelines

Guide: `docs/guide/blur.md` · Source: `miuix-blur/.../blur/`.

- **Unit trap**: `Modifier.textureBlur` / `textureEffect` / `progressiveTextureBlur` take **dp**.
- Inside `drawBackdrop(effects = { ... })`, `BackdropEffectScope.blur` / `progressiveBlur` take **pixels** (e.g. `20f * density`). `BlurDefaults.MaxBlurRadius` is `100f`.
- **Single-pass fill**: pass `backgroundColor` or `onDrawUnderlay` to `rememberLayerBackdrop(...)`.
- `LayerBackdrop` automatically skips sampling an ancestor capture or actively recording layer (self-sampling guard).
- **Offscreen compositing**: `BackdropPipeline.requiresOffscreenCompositing` defaults to `true`; return `false` only when `drawFront` is empty and `contentBlendMode == BlendMode.SrcOver`.
- **Disable cleanly**: use `drawBackdrop(enabled = ...)`. `blurRadius = 0f` still runs blends; `alpha = 0f` does not disable blur.
- **MediaTek resume trap**: `rememberLayerBackdrop()` recreates its default `GraphicsLayer` on resume, returning a **new `LayerBackdrop`** — key derived state on `backdrop`.
- **Tiling & cost**: offscreen blur textures cap at **4096 px**. `ProgressiveBlur.*` renders a full-resolution clear pass alongside blur — restrict to bars/edge bands, not large cards.
- Compose `Modifier.blur` blurs the node itself, not a recorded backdrop.

## Material and Edge Strokes

Guide: `docs/guide/material.md` · Source: `miuix-material/.../material/`.

- Capability & cache helpers (`top.yukonga.miuix.kmp.material`): `isRuntimeShaderSupported`, `isRenderEffectSupported`, `RuntimeShaderCache`, `LocalRuntimeShaderCache`, `ShaderBrushCache`.
- `DeviceTilt` and `rememberDeviceTilt` live in `top.yukonga.miuix.kmp.material.sensor`.
- Use `EdgeStrokes` for ordinary blurred rims and `GlassEdgeStrokes` for Glass panels; draw strokes separately from `drawBackdrop` with the matching shape.
- `GlassShape(extension = GlassDefaults.Extension)` (`1.1f`, clamped `[1f, 2f]`; replaces removed `smoothing`). `GlassShape.requiresContinuousMask(size, density)` returns `false` when `extension <= 1f` or no corner extends.
- `GlassCapsule` (`top.yukonga.miuix.kmp.material`): capsule `GlassShape` with radius = half shorter side.
- **Tilt-driven lights** (avoid 50Hz recomposition):

```kotlin
val primaryLight by rememberTiltLightState(
    base = EdgeLightSource(0.5f, 0.5f, -0.5f, intensity = 0.4f),
    sensitivity = 0.1f,
)
Modifier
    .drawBackdrop(backdrop = backdrop, shape = { shape }, effects = { blur(20f * density) })
    .edgeStroke(shape = shape, stroke = { EdgeStrokes.MiddleLight.copy(primary = primaryLight) })
```

- `Modifier.glass(..., stroke = { ... })` and `Modifier.glassPanel(..., stroke = { ... })` read stroke providers in draw phase without rebuilding blur pipelines.

## Squircle

Guide: `docs/guide/squircle.md` · Source: `miuix-squircle/.../squircle/` (transitive via `miuix-ui`).

- Public modifiers: `squircleBackground`, `squircleClip`, `squircleSurface`, `squircleBorder`, plus layout-direction-agnostic `absoluteSquircleBackground` / `Surface` / `Clip`.
- Helper: `rememberSquircleShape(shape)` (`top.yukonga.miuix.kmp.squircle`) resolves `RoundedCornerShape`, `AbsoluteRoundedCornerShape`, or `GlassShape` against `isSquircleEnabled()`; `Surface` uses its supplied `shape` as-is.
- There is **no** `SquircleShape` class. Low-level `Path.addSquircleRect` supports uniform and per-corner pixel radii (`SquircleDefaults.Extension = 1.1f`, clamped `[1.0, 2.0]`).
- Below Android API 33 or when `LocalSquircleEnabled` is `false`, modifiers fall back automatically to `RoundedCornerShape`.
- Circular capsules (`extension = 1.0f`) bypass the offscreen layer; oversized nodes (`> 4096 px` side or `> 4096 × 2160` area) fall back to cached `Path` clipping. For clipped content redrawing every frame (video/live canvas), prefer `Modifier.clip(rememberSquircleShape(...))` to avoid Android offscreen cache misses.
