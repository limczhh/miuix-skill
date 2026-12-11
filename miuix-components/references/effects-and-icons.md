# Custom Blur, Material, Squircle, and Variable Symbols

Use for variable symbol icons (`miuix-icons-symbol`, `MiuixIcons.Symbol.*`), low-level `miuix-blur` / `miuix-material` rendering pipelines, `EdgeStroke` / `TiltLight`, and `miuix-squircle` continuous corners at pinned `0.9.5-rc06`.

Contents: [Icons](#icons) · [Custom blur pipelines](#custom-blur-pipelines) · [Material & edge strokes](#material-and-edge-strokes) · [Squircle](#squircle)

## Icons

Guide: `docs/guide/icons.md`; sources: `miuix-core/.../icon/MiuixIcons.kt`, `miuix-icons-symbol/.../icon/symbol/`, `miuix-icons-symbol/.../symbol/`.

- **Module & imports (`miuix-icons-symbol`)**: Add `top.yukonga.miuix.kmp:miuix-icons-symbol:0.9.5-rc06` explicitly when app code uses built-in icons (`miuix-ui`/`miuix-preference`/`miuix-glass` pull it via `implementation` only). Import `top.yukonga.miuix.kmp.icon.MiuixIcons` together with each needed symbol property from `top.yukonga.miuix.kmp.icon.symbol.<Name>` (580 continuously variable symbols, DCE-friendly per-symbol imports).
- **Exact symbol names**: Common symbols in `MiuixIcons.Symbol` include **`Ok`**, **`Next`**, **`Close1`/`Close2`/`Close3`**, **`Sort1`/`Sort2`**, **`CallOutMenu`**, **`SearchBoxClear`**, `Back`, `Search`, `Sidebar`, `SidebarExpand`, `TopNavigation`, `Settings`, and `XiaomiListen` — verify exact names in `docs/guide/icons.md` or `miuix-icons-symbol/.../icon/symbol/` instead of guessing Material-style names (`Check`, `ArrowRight`, `Close`, `Sort`).
- **Three rendering paths (`top.yukonga.miuix.kmp.symbol`)** and **`SymbolWeights`** (`150f..700f`: `Min = 150f`, `Light = 250f`, `Normal = 305f`, `Regular = 330f` default, `Medium = 430f`, `Demibold = 500f`, `Max = 700f`):
  - **`Symbol(symbol, contentDescription, modifier, weight = symbol.defaultWeight, tint = Color.Unspecified)`** (plus draw-phase `weight: () -> Float, tint: ColorProducer?` overload): when `tint == Color.Unspecified`, colored symbols use `symbol.defaultColor` and monochrome symbols default to **`Color.Black`** (explicitly pass `MiuixTheme.colorScheme.*` or use `Icon`).
  - **`Icon(painter = rememberSymbolPainter(MiuixIcons.Symbol.<Name>, weight = ..., defaultSize = 24.dp), ...)`** (plus draw-phase `weight: () -> Float` overload): inherits Miuix `Icon` `tint`/`LocalContentColor` & `alpha`, reuses a `Path`, and handles OriginOS forced-dark path `ColorFilter` isolation internally.
  - **`symbol.toImageVector(weight = ..., defaultSize = 24.dp)`**: materializes a static `ImageVector` for APIs requiring `ImageVector` (`NavigationItem`, `NavigationBarItem`, `FloatingNavigationBarItem`, `NavigationRailItem`, `GlassNavigationItem`, `GlassPopupItem`, `GlassSearchOverlay`); cache via `remember` or `lazy` rather than rebuilding per recomposition.

```kotlin
import top.yukonga.miuix.kmp.basic.Icon
import top.yukonga.miuix.kmp.icon.MiuixIcons
import top.yukonga.miuix.kmp.icon.symbol.Search
import top.yukonga.miuix.kmp.symbol.Symbol
import top.yukonga.miuix.kmp.symbol.SymbolWeights
import top.yukonga.miuix.kmp.symbol.rememberSymbolPainter
import top.yukonga.miuix.kmp.symbol.toImageVector
import top.yukonga.miuix.kmp.theme.MiuixTheme

// 1) Direct Symbol (pass tint explicitly for monochrome symbols)
Symbol(MiuixIcons.Symbol.Search, contentDescription = "Search", weight = SymbolWeights.Medium, tint = MiuixTheme.colorScheme.onBackground)

// 2) Miuix Icon via rememberSymbolPainter (inherits LocalContentColor + continuous weight)
Icon(painter = rememberSymbolPainter(MiuixIcons.Symbol.Search, weight = 420f), contentDescription = "Search")

// 3) Cached ImageVector for Navigation* / Glass* APIs requiring ImageVector
val searchVector = remember { MiuixIcons.Symbol.Search.toImageVector(weight = SymbolWeights.Regular) }
```

- **Placement**: Wrap clickable icons in `IconButton` (40 dp target; do not apply `.clickable` to `Icon` / `Symbol`). Both default to 24 dp if unsized; pass `contentDescription = null` for purely decorative glyphs beside text.

## Custom Blur Pipelines

Guide: `docs/guide/blur.md`; source: `miuix-blur/.../blur/`.

- **Unit distinction**: `Modifier.textureBlur`, `textureEffect`, `progressiveTextureBlur`, and `BackdropEffectScope.textureBlurEffect` / `progressiveTextureBlurEffect` take **dp**; inside `drawBackdrop(effects = { ... })`, `BackdropEffectScope.blur` / `progressiveBlur` take **pixels** (e.g., `20f * density`). `BlurDefaults.MaxBlurRadius` is `100f`.
- **Single-pass fill, self-sampling guard, bypass & offscreen compositing**: Pass `backgroundColor` and `onDrawUnderlay` to `rememberLayerBackdrop(graphicsLayer, backgroundColor = ..., onDrawUnderlay = ...)` (`LayerBackdrop` automatically skips sampling an ancestor capture or an actively recording layer to avoid self-sampling recursion). `BackdropPipeline.requiresOffscreenCompositing` defaults to `true` (size-dependent override delegates to it); return `false` when `drawFront` is empty and `contentBlendMode == BlendMode.SrcOver` so the host stays on `CompositingStrategy.Auto` (`textureBlur`/`textureEffect`/`progressiveTextureBlur` isolate offscreen by default — use a custom `BackdropPipeline` for direct drawing; non-`SrcOver` `contentBlendMode` always forces offscreen). Use `drawBackdrop(enabled = ...)` to bypass cleanly (`blurRadius = 0f` still runs blends; `alpha = 0f` does not disable blur).
- **Resume lifecycle (MediaTek), tiling & bounds**: On Xiaomi MediaTek devices, `rememberLayerBackdrop()` recreates its default capture `GraphicsLayer` on resume, returning a **new `LayerBackdrop`** — key derived objects on the returned `LayerBackdrop` rather than unkeyed `remember` (caller-supplied `graphicsLayer` lifetimes remain caller-managed). Offscreen blur textures cap at **4096 px** with culled tile drawing when oversized, progressive blur draws clip to visible band bounds, and edge-clamped backdrop sampling resets stale bounds on `layerBlock` or detached coordinates (`BackdropEffectScope.backdropTextureOrigin` / `backdropInputTextureSize` expose clipped texel metrics under `@InternalGraphicsResourceApi`).
- **Progressive blur cost & blend isolation**: `ProgressiveBlur.Top`/`.Bottom`/`.Left`/`.Right` (`ProgressiveNoiseCoefficient = 0f`) renders a full-resolution clear pass alongside the blur — restrict it to bars/edge bands rather than large cards. Default blur keeps foreground sharp; `contentBlendMode = BlendMode.DstIn` masks sampled blur with content alpha. Compose `Modifier.blur` blurs the node itself, not a recorded backdrop.

## Material and Edge Strokes

Guide: `docs/guide/material.md`; sources: `miuix-material/.../material/`.

- Capability & cache imports (`top.yukonga.miuix.kmp.material`): `isRuntimeShaderSupported`, `isRenderEffectSupported`, `RuntimeShader`, `RuntimeShaderCache`, `DefaultRuntimeShaderCache`, `LocalRuntimeShaderCache`, `ShaderBrushCache`, `isRuntimeShaderBrushImmutable`, `createGlassShadowShader`, `drawGlassShadowForSize`. `DeviceTilt` and `rememberDeviceTilt` live in `top.yukonga.miuix.kmp.material.sensor`.
- **`EdgeStroke` vs `Glass`**: Select `EdgeStrokes` for ordinary blurred rims and `GlassEdgeStrokes` for Glass panels. Draw strokes separately from `drawBackdrop` using the matching shape. `drawEdgeStroke` is skipped cleanly when runtime shaders are unsupported, and `GlassShape.requiresContinuousMask(size, density)` lets `Glass` skip offscreen `drawGlassMask` passes on rectangles, circles, capsules, or zero-smoothing shapes.
- **Tilt-driven lights (avoid 50Hz recomposition)**:

```kotlin
val primaryLight by rememberTiltLightState(
    base = EdgeLightSource(0.5f, 0.5f, -0.5f, intensity = 0.4f),
    sensitivity = 0.1f, // UV shift per radian
)

Modifier
    .drawBackdrop(backdrop = backdrop, shape = { shape }, effects = { blur(20f * density) })
    .edgeStroke(shape = shape, stroke = { EdgeStrokes.MiddleLight.copy(primary = primaryLight) })
```

  `Modifier.glass(..., stroke = { ... })` and `Modifier.glassPanel(..., stroke = { ... })` also read stroke providers in the draw phase without triggering recomposition or rebuilding blur pipelines. (`rememberTiltLight` remains available if a composition-time value is specifically required.)

## Squircle

Guide: `docs/guide/squircle.md`; source: `miuix-squircle/.../squircle/`. Already included transitively by `miuix-ui`.

- **Public modifiers**: `Modifier.squircleBackground`, `squircleClip`, `squircleSurface` (single offscreen layer for fill + child clip), `squircleBorder` (path-based, includes deferred `width: () -> Dp` & `color: () -> Color` overloads), plus layout-direction-agnostic **`absoluteSquircleBackground`**, **`absoluteSquircleSurface`**, **`absoluteSquircleClip`** (`topLeft`, `topRight`, `bottomRight`, `bottomLeft`). There is **no** `SquircleShape` class.
- **Low-level Path**: `Path.addSquircleRect` provides both uniform `cornerRadius: Float` and per-corner `topLeft, topRight, bottomRight, bottomLeft: Float` pixel overloads (`extension` clamped to `[1.0, 2.0]`, default `SquircleDefaults.Extension = 1.1f`, `squircleEnabled` flag).
- **Fallbacks & fast paths**:
  - Below Android API 33 or when `LocalSquircleEnabled` is `false` (`isSquircleEnabled()` returns `false`), all squircle modifiers fall back automatically to matching `RoundedCornerShape` geometry.
  - Pure capsules (corners >= half of shorter side) bypass offscreen layers using hardware `CircleShape`; oversized nodes (either side `> 4096 px` or area `> 4096 × 2160`) fall back to cached `Path` clipping.
