# Glass Components and Blur Controls

Guidebook for Glass/translucent/backdrop-sampled UI and runtime fallbacks (`0.9.5-rc07`).
Inspect `docs/components/glass/glass*.md`, `docs/demo/src/commonMain/kotlin/Glass*Demo.kt`, and `miuix-glass/.../glass/*.kt` for full signatures.
For custom Blur shaders, TiltLight, Squircle, and Symbols, see [Effects & icons](effects-and-icons.md).

Contents: [recording contract](#background-sampling-contract) · [bars, nav & tabs](#glass-bars-navigation-and-tabs) · [actions & cards](#glass-actions-and-cards) · [dialogs, sheets & adapters](#glass-overlays-and-glasscard) · [BoxScope popups](#boxscope-glass-popups) · [search & text field](#glass-search-and-text-input) · [modifiers & adapters](#low-level-surfaces-and-adapters) · [blur & fallback matrix](#blur-controls-and-fallback-matrix)

## Background Sampling Contract

Guide: `docs/guide/glass.md` · Packages: `.glass`, `.blur`, `.material`.

1. Create `val backdrop = rememberLayerBackdrop(backgroundColor = MiuixTheme.colorScheme.surface)` (key derived state on `backdrop`; MediaTek resume returns a new instance).
2. Apply `Modifier.layerBackdrop(backdrop)` to the recorded opaque background/content subtree.
3. Place the Glass surface **outside** that recorded layer (sibling or outer layer) and pass `backdrop`.
4. Exclude Glass surfaces, dialog/sheet scrims, and the `Scaffold` popup host from recording.
5. **An unrecorded `Backdrop` is NOT a blur-off switch** — use each component's fallback contract below.

## Glass Bars, Navigation, and Tabs

- **`GlassTopAppBar`** (`glasstopappbar.md`, `GlassTopAppBarDemo.kt`):
  - Two overloads: `ScrollBehavior`-driven or explicit `isContentScrolled`. Supports `showAlternateButtons` / `alternateNavigationIcon` / `alternateActions` to swap bar controls.
  - `modifier` sizes outer frame/band; `contentModifier` applies foreground safe insets. `expandable = false` for compact fixed title; default controls sit ≥ `12.dp` from window top (aligned with `GlassNavigationRail`).
  - Progressive band (`BandOverhang = 10.dp`, floored to `ProgressiveBlurOverhang = 18.dp`, `ProgressiveBlurRadius = 20.dp`, `ProgressiveBlurRampDistance = 48.dp`) needs non-null `backdrop`; `titleBlurRadius = 0.dp` disables title blur independently.
  - Default `bandBrush` scales with collapse progress when `expandable = true`, or scroll state otherwise. Custom `Brush` falls back to flat background.
- **`GlassNavigationBar` & `GlassActionBar`** (`glassnavigationbar.md`, `GlassNavigationBarDemo.kt`):
  - `GlassNavigationBar` takes `items: List<GlassNavigationItem>`, `selectedIndex`, `onSelect`, `backdrop: Backdrop?` (cached `ImageVector` icons), optional `capsuleMaxWidth`; dynamic themes tint selection/indicator with `primary`.
  - `GlassActionBar` (`#glassactionbar`): contextual bottom action capsule (`items`, `onAction`, `backdrop`, `enterDelayMillis = 100L` when replacing an exiting nav bar).
  - `backdrop = null` disables sampling; `material = null` does not. Changing `visible` blurs the bar group (no separate off switch). Bottom gap derives from screen corner radius (`(R × 0.38).coerceIn(12.dp, 28.dp)`, fallback `21.dp`).
- **`GlassNavigationRail`** (`glassnavigationrail.md`, `GlassNavigationRailDemo.kt`):
  - Uses `rememberGlassNavigationRailState(initialExpanded = true)` (`expanded`, `progress`). `MinTopInset = 8.dp`; `defaultWindowInsetsPadding = true` respects parent `windowInsetsPadding`.
  - Full-space overlay morphing into a top capsule — coordinate clearance & `centerObstructionStart` from `progress`.
- **`GlassTabRow` / `GlassScrollableTabRow` / `GlassSegmentedTabRow`** (`glasstabrow.md`, `GlassTabRowDemo.kt`):
  - All three take **`selectedIndex` / `onSelect`** (ordinary `TabRow` takes `selectedTabIndex` / `onTabSelected`).
  - Turn off material on supported runtimes via **`surfaceAlpha = 0f`** (keeps selection & resting visuals).
  - `GlassTabRow` and `GlassScrollableTabRow` accept `Backdrop?`; **`GlassSegmentedTabRow` requires non-null `Backdrop`** and needs a parent intent lock.

## Glass Actions and Cards

- **`GlassIconButton`** (`glassiconbutton.md`, `GlassIconButtonDemo.kt`):
  - **NO `enabled` parameter** — use ordinary `IconButton` or a semantic disable wrapper if disabling is required.
  - Inherits header backdrop/material inside `GlassTopAppBar` and `GlassBottomSheet`; standalone usage requires explicit `backdrop`.
- **`GlassFloatingActionButton` & `GlassFloatingToolbar`** (`glassfloatingactionbutton.md`, `glassfloatingtoolbar.md`, `GlassFloating*Demo.kt`):
  - Put in `Scaffold` floating slots; toolbar spells `outSidePadding`. Set `stroke = null` / `shadow = null` to omit rim/shadow.

## Glass Overlays and GlassCard

`GlassDialog`, `GlassBottomSheet`, and `GlassDropdownPreference` are **`Scaffold`-hosted** (`MiuixPopupHost`). Keep composed until exit finishes; exclude host/scrim from `backdrop`.

- **`GlassDialog` & `GlassDialogButton`** (`glassdialog.md`, `GlassDialogDemo.kt`):
  - Uses `DialogMotion.Glass`; actions use `GlassDialogButton(onClick, role = ...)` with `RowScope` `content` lambda (not `text = "..."`). `GlassDialogDemo` spaces buttons `12.dp`.
- **`GlassBottomSheet`** (`glassbottomsheet.md`, `GlassBottomSheetDemo.kt`):
  - **`progressiveBlur: Boolean = false` by default**: when `false`, header sits above body and `innerPadding` is **`0.dp`**.
  - Set `progressiveBlur = true` to overlay header with `GlassMotion.headerBandFade()` (triggers at `scrollOffset() > 0.5f`) and consume `innerPadding`.
  - Defaults `insideMargin = GlassBottomSheetDefaults.InsideMargin`; **omits bottom edge stroke** on sheet and overscroll extension.
  - Header reserves space whenever any of `title`, `startAction`, `endAction` is non-null (even `title = ""`).
- **`GlassCard`** (`glasscard.md`, `GlassCardDemo.kt`):
  - For grouping inside `GlassBottomSheet`/`GlassDialog`. Draws translucent fill over blur (auto-switches to opaque `surfaceContainer` in light/Monet sheet fallback); does not sample backdrop.
- **`GlassDropdownPreference`** (`glassdropdownpreference.md`, `GlassDropdownPreferenceDemo.kt`): supports `items` + `selectedIndex`, single `entry: DropdownEntry`, or grouped `entries: List<DropdownEntry>` (`collapseOnSelection`). Component owns expansion.

```kotlin
GlassBottomSheet(
    onDismissRequest = { showSheet = false },
    show = showSheet,
    backdrop = backdrop,
    progressiveBlur = true, // Defaults to false (0.dp innerPadding when false)
    title = "More options",
) { innerPadding ->
    Column(Modifier.verticalScroll(rememberScrollState()).padding(innerPadding)) {
        GlassCard { /* Grouped content */ }
    }
}
```

## BoxScope Glass Popups

`GlassIconDropdownMenu`, `GlassPopup`, `GlassDropdownPopup`, `GlassTransformPopup`, and `GlassSecondaryPopup` are **`BoxScope` components** (not `MiuixPopupHost`).
Compose in the same root `BoxScope` as their anchor (outside recorded content) and keep composed through exit.
Demos: `GlassPopupDemo.kt`, `GlassDropdownPopupDemo.kt`, `GlassTransformPopupDemo.kt`, `GlassSecondaryPopupDemo.kt`, `example/shared/.../MainPage.kt`.

- **High-level first**: for `GlassIconButton` action/cascading menus, use `BoxScope.GlassIconDropdownMenu(entries = ...)` directly.
- Drop to `GlassTransformPopup` + `GlassSecondaryPopup` **only** for custom non-menu panel UI.
- **`horizontalAlignment` defaults to `Alignment.End`**; scrollable panels attach a non-interactive `verticalScrollBar` and clamp to safe-area + host bounds.
- Pair `val anchor = rememberGlassPopupAnchor()` with `Modifier.glassPopupAnchor(...)` on `GlassIconButton` and `Modifier.glassPopupAnchorContent(anchor)` on its icon.

```kotlin
// 1) Recommended high-level pattern (GlassIconDropdownMenu with cascading DropdownEntry):
val anchor = rememberGlassPopupAnchor()
var showMenu by remember { mutableStateOf(false) }

GlassIconButton(
    onClick = { showMenu = !showMenu },
    modifier = Modifier.glassPopupAnchor(
        anchor = anchor,
        cornerRadius = GlassTopAppBarDefaults.ButtonSize / 2,
        floating = true,
    ),
) {
    Icon(
        imageVector = MiuixIcons.Symbol.More.toImageVector(),
        contentDescription = "More",
        modifier = Modifier.size(28.dp).glassPopupAnchorContent(anchor),
    )
}

GlassIconDropdownMenu(
    show = showMenu,
    onDismissRequest = { showMenu = false },
    anchor = anchor,
    anchorContent = {
        Icon(MiuixIcons.Symbol.More.toImageVector(), contentDescription = null, modifier = Modifier.size(28.dp))
    },
    entries = entries,
    backdrop = pageBackdrop,
    collapseOnSelection = false,
)
```

For low-level custom `GlassTransformPopup` + `GlassSecondaryPopup` choreography (separate `secondaryPresent`/`showSecondary`, frozen `rowBounds`, `arrowRotation`), copy `docs/demo/src/commonMain/kotlin/GlassTransformPopupDemo.kt` and `GlassSecondaryPopupDemo.kt`.

## Glass Search and Text Input

- **`GlassSearchOverlay`** (`glasssearchoverlay.md`, `GlassSearchOverlayDemo.kt`): in-page search (not a route). Keep outside recorded scene through collapse (`ProgressiveBlurOverhang = 18.dp`).
  - **Closed internal constraints** (check before adopting):
    1. **Query state**: hoist `queryState: TextFieldState` to read/set text (`setTextAndPlaceCursorAtEnd`); still clears whenever `expanded` changes.
    2. **No `onSearch` callback**: hardcodes `ImeAction.Done` and hides keyboard.
    3. **Opaque `colors.surface` full-screen backdrop**: hides wallpaper/image background underneath.
  - **Alternatives**: ordinary `SearchBar` + `InputField(color = Color.Transparent)`, or custom `GlassTextField` / `BasicTextField` + `glassPanel`.
- **`GlassTextField`** (`glasstextfield.md`, `GlassTextFieldDemo.kt`): Glass colors around `TextField`; use `TextFieldState` overload.

## Low-Level Surfaces and Adapters

- **Overlay adapters**: `glassDialogSurface` / `glassBottomSheetSurface` pair with `DialogMotion.Glass` / `SheetMotion.Glass` on `Overlay*` only (`Window*` lacks `surface` slots).
- `glassSurface(backdrop, visuals)` returns `@Composable (Shape) -> Modifier` for cascading popup `surface` overloads.
- **`Modifier.glassPanel` vs `Modifier.glass`**: `glassPanel` accepts `Backdrop?` + optional `fallback: Modifier?` (added inside the clip when backdrop effects are unavailable); `glass` requires non-null `Backdrop` (`enabled = false` bypasses).
- `GlassPopup` / `GlassDropdownPopup` also accept `DropdownEntry` / `entries` and `onDismissFinished`; `GlassPopupItem(item: DropdownItem, onClick)` renders shared items.
- Both `glass` and `glassPanel` have deferred `stroke: () -> EdgeStroke?` overloads so `rememberTiltLightState` avoids recomposition.

## Blur Controls and Fallback Matrix

There is **no global library `enableBlur` flag**.
Distinguish `isRuntimeShaderSupported()` (API 33+) vs `isRenderEffectSupported()` (API 31+).
`blurRadius = 0f` removes radius only, **not** blends; `alpha = 0f` is **not** a disable switch.

| Component / effect | Sampling enabled | App turns sampling off | Runtime shaders unsupported |
|---|---|---|---|
| Ordinary `TopAppBar`/`SmallTopAppBar`/`NavigationBar`/`FloatingNavigationBar` | Caller wrapper adds `textureBlur` (+ `edgeStroke` on floating) | Remove wrapper & restore `surface`/`surfaceContainer` | Same ordinary solid surface |
| Ordinary `Card`/`IconButton`/`FAB`/`Toolbar`/`Rail`/`TabRow` | No internal sampler | Keep ordinary surface or gate app modifier | Same ordinary surface |
| Ordinary `SearchBar` / `InputField` | `InputField(color = Transparent)` over caller blur | Restore `surfaceContainerHigh` | Same ordinary capsule |
| `textureBlur`, `textureEffect`, `progressiveTextureBlur`, `drawBackdrop` | Sample separately recorded backdrop | `enabled = false`; caller provides fill | Bypassed; no auto opaque fill |
| `GlassTopAppBar` | Action/tab material + optional `progressiveBlur` | `backdrop = null`; gradient `bandBrush` remains | Non-progressive gradient band; title blur separate |
| `GlassNavigationBar` / `GlassNavigationRail` | Sampled material | `backdrop = null` -> `surfaceContainer`; `visible` blur still runs | Panel fill + shadow fallback; no bloom rim |
| `GlassTabRow` / `GlassScrollableTabRow` / `GlassSegmentedTabRow` | Active material + ramp | Pass **`surfaceAlpha = 0f`** (`Backdrop?` on first two; non-null on segmented) | Material ramp forced to 0; track & shadow remain |
| `GlassDialog`, `GlassBottomSheet`, typed surface adapters | Sample scrim-adjusted page; sheet `progressiveBlur` blurs body | `backdrop = null` -> `containerColor`; sheet header falls back to fade | Fill fallback; no shader stroke |
| `GlassPopup` family / `glassSurface` | Resolved scene/anchor material | `visuals.containerColor`; transition blur independent | Container fill; no shader stroke |
| `GlassCard`, `GlassPopupItem`, `GlassDialogButton` | No independent sampler | `GlassCard` uses `surfaceContainer` on light/Monet sheet fallback | Same colors/interaction |
| `GlassSearchOverlay` | Progressive header + pills over internal result scene | Opaque full-screen search geometry | Query/focus/Back ownership preserved |
| `Modifier.glassPanel` / `Modifier.glass` | Glass pipeline | `glassPanel(null)` -> `fallback` or clip only; `glass(enabled = false)` bypasses | Same |

- **Independent `RenderEffect` blurs** (unaffected by `backdrop = null`): `GlassTopAppBar` title blur (`titleBlurRadius = 0.dp`), `GlassNavigationBar.visible` group blur (no off switch), popup morph/exit blur.
- **Inherited sampling chains**: gate parent/anchor too (`GlassIconButton` inherits header `buttonBackdrop`; `GlassTransformPopup` falls back to `anchor.surface.backdrop`; `GlassSecondaryPopup` falls back to `materialAnchor`).
