# Bars, Scroll, Refresh, Pagers, and Navigation Chrome

Inspect pinned `0.9.5-rc07` `.kt` source and `docs/demo/` for full signatures.

Contents: [TopAppBar](#top-app-bar-and-scrollbehavior) · [PullToRefresh & overscroll](#pulltorefresh-and-overscroll) · [ScrollBars](#scrollbars) · [TabRow & Pager](#tabrow-and-pager) · [BreadcrumbBar](#breadcrumbbar) · [Cards & SmallTitle](#cards-and-smalltitle) · [NavigationBar & Floating](#navigationbar-and-floatingnavigationbar)

## Top App Bar and ScrollBehavior

Doc: `docs/components/basic/topappbar.md` · Demo: `docs/demo/src/commonMain/kotlin/TopAppBarDemo.kt` · Source: `miuix-ui/.../basic/TopAppBar.kt`.

- `TopAppBar` / `SmallTopAppBar` take `title: String`, `scrollBehavior: ScrollBehavior?`, and `RowScope` actions.
- `TopAppBar(expandable = false)` keeps a compact title at rest; `SmallTopAppBar` is always compact (no `largeTitle`).
- Both expose `centerObstructionStart` for collapsed rail clearance (`TopAppBarDefaults.TitleControlSpacing = 12.dp`).
- Low-level `TopAppBarLayout` is public in `.basic` for custom `titleBlurRadius` (read `titleAlpha` in its deferred callback).
- **Top insets & background**:
  - Ordinary layouts apply `.background(color)` **before** `.windowInsetsPadding(WindowInsets.systemBars.only(WindowInsetsSides.Top))`.
  - `defaultWindowInsetsPadding = false` only disables **horizontal** cutout/nav-bar padding; the top inset stays active unless consumed.
- **Collapsing (`MiuixScrollBehavior`)**:
  - Scrollable child attaches `scrollBehavior.nestedScrollConnection`.
  - `TopAppBarState` exposes `overscrollOffset`, `visualContentOffset`, and snapshot-backed `heightOffsetLimit`.
  - `GlassTopAppBar` takes `modifier` (outer frame) + `contentModifier` (inner controls); no `visualContentOffset`; `BandOverhang = 10.dp`.

```kotlin
val scrollBehavior = MiuixScrollBehavior()
Scaffold(topBar = { TopAppBar(title = "Home", scrollBehavior = scrollBehavior) }) { innerPadding ->
    LazyColumn(
        modifier = Modifier
            .fillMaxSize()
            .scrollEndHaptic()
            .overScrollVertical()
            .nestedScroll(scrollBehavior.nestedScrollConnection),
        overscrollEffect = null,
        contentPadding = innerPadding,
    ) { /* Content */ }
}
```

## PullToRefresh and Overscroll

Doc: `docs/components/basic/pulltorefresh.md` · Demo: `docs/demo/src/commonMain/kotlin/PullToRefreshDemo.kt` · Guide: `docs/guide/utils.md`.

Choose **one** topology — never attach `scrollBehavior.nestedScrollConnection` in both `PullToRefresh` and the inner list:

```kotlin
// Topology A: PullToRefresh owns topAppBarScrollBehavior
PullToRefresh(
    isRefreshing = isRefreshing,
    onRefresh = onRefresh,
    contentPadding = innerPadding,
    topAppBarScrollBehavior = scrollBehavior,
) {
    LazyColumn(contentPadding = innerPadding) { /* Do NOT attach nestedScrollConnection here */ }
}

// Topology B: List owns overScrollVertical bridge and nestedScrollConnection
PullToRefresh(
    isRefreshing = isRefreshing,
    onRefresh = onRefresh,
    contentPadding = innerPadding, // Leave topAppBarScrollBehavior null
) {
    LazyColumn(
        modifier = Modifier
            .overScrollVertical(onOffsetChanged = { scrollBehavior.state.overscrollOffset = it })
            .nestedScroll(scrollBehavior.nestedScrollConnection),
        contentPadding = innerPadding,
    ) { /* Content */ }
}
```

- `PullToRefreshState`: default `rememberPullToRefreshState(refreshThreshold = 0.25f)`; `onPullProgress` emits `0f..1f`. Hoist `isRefreshing` logically.
- `Modifier.overScrollVertical(onOffsetChanged = null, isEnabled = { true })` (param is `onOffsetChanged`, not `onOverscroll`); reports damped offset through rebound/zero reset.
- `Modifier.scrollEndHaptic(hapticFeedbackType = HapticFeedbackType.TextHandleMove)` triggers haptic at list boundaries.
- Theme `LocalOverscrollFactory` (`MiuixOverscrollFactory`) is separate from explicit overscroll modifiers.
- On `LazyRow` needing unclipped cross-axis shadows, pass `overscrollEffect = remember { MiuixOverscrollEffect(clipToBounds = false) }`.

## ScrollBars

Source: `miuix-ui/.../basic/ScrollBar.kt` · Example: `example/shared/src/commonMain/kotlin/SettingsPage.kt`, `MainPage.kt`.

- `VerticalScrollBar`, `HorizontalScrollBar`, `Modifier.verticalScrollBar`, `Modifier.horizontalScrollBar` require `@OptIn(ExperimentalScrollBarApi::class)`.
- `rememberScrollBarAdapter(scrollState, reverseLayout = false)` supports `ScrollState`, lazy containers, and `PagerState`.
- Default touch target: `ScrollBarDefaults.TouchTargetWidth = 24.dp`. Pass `trackPadding = contentPadding` to avoid overlapping headers/footers.
- Use `interactive = false` for non-interactive indicators (built into `ListPopupColumn`, dropdown dialogs, and scrollable `GlassPopupSurface`).

## TabRow and Pager

Doc: `docs/components/basic/tabrow.md` · Demo: `docs/demo/src/commonMain/kotlin/TabRowDemo.kt` · Guide: `docs/guide/utils.md`.

- **Parameter asymmetry**:
  - `TabRow` / `TabRowWithContour` take **`selectedTabIndex` / `onTabSelected`**.
  - `GlassTabRow` / `GlassScrollableTabRow` / `GlassSegmentedTabRow` take **`selectedIndex` / `onSelect`**.
- Neither commits an optimistic index in `onTabSelected`; `TabRowWithContour` uses a 200 ms linear tween indicator.
- Inside blurred bars, clear strip fill with `TabRowDefaults.tabRowColors(backgroundColor = Color.Transparent)`.
- **`PagerGestureUtils`**: `PagerInterceptionMode` has `Native` and `CrossAxis`. `CrossAxis` requires **all four** coordinated settings:

```kotlin
val flingBehavior = PagerDefaults.flingBehavior(state = pagerState, snapAnimationSpec = PagerNavigationSpringSpec)
HorizontalPager(
    state = pagerState,
    modifier = Modifier.pagerGestureOverride(pagerState = pagerState, flingBehavior = flingBehavior, mode = PagerInterceptionMode.CrossAxis),
    userScrollEnabled = false, // Restore true when switching back to Native
    overscrollEffect = null,   // Suppress horizontal translation at first/last page edge
    flingBehavior = flingBehavior,
    pageNestedScrollConnection = PagerGestureNestedScrollConnection,
) { page -> /* Content */ }
```

- Programmatic spring snap: `pagerState.springAnimateToPage(index)`. `pagerGestureOverride` preserves `pageLeft`/`pageRight` accessibility semantics.

## BreadcrumbBar

Doc: `docs/components/basic/breadcrumbbar.md` · Demo: `docs/demo/src/commonMain/kotlin/BreadcrumbBarDemo.kt`.
Pass an optional Compose `LazyListState` (separate from vertical scroll state); callback reports item index only.

## Cards and SmallTitle

Demos: `docs/demo/src/commonMain/kotlin/CardDemo.kt`, `SmallTitleDemo.kt`.

- `Card`: no `shape`, `elevation`, or `border`. Use `cornerRadius`, `insideMargin`, `colors = CardDefaults.defaultColors()`, and `onClick`/`onLongPress`/`holdDownState`.
- Defaults: `CardDefaults.CornerRadius = 16.dp`, `CardDefaults.InsideMargin = PaddingValues(0.dp)`, `SmallTitleDefaults.InsideMargin = PaddingValues(28.dp, 8.dp)`.
- Inside Glass sheets/dialogs, use [`GlassCard`](glass-and-blur.md#glass-overlays-and-glasscard).

## NavigationBar and FloatingNavigationBar

Doc: `docs/components/basic/navigationbar.md` · Demo: `docs/demo/src/commonMain/kotlin/NavigationBarDemo.kt`.

- Designed for **2–5 items**; `NavigationBarItem` is a `RowScope` extension, `FloatingNavigationBarItem` is top-level.
- Both take **`icon: ImageVector` and `label: String`** (not `itemIcon`). Cache `MiuixIcons.Symbol.<Name>.toImageVector()` via `remember`.
- `colors` precedes optional `badge` (use named `badge = { Badge { ... } }` if omitting `colors`).
- `NavigationRailItem` (`NavigationRailDemo.kt`) also uses `icon: ImageVector, label: String` and has no `colors` parameter.
- Place `FloatingNavigationBar` in `Scaffold.bottomBar`. Watch spelling: **`horizontalOutSidePadding`** (capital `S`).
- With `defaultWindowInsetsPadding = true`, bottom bars take the max of system bottom insets (`navigationBars`, `displayCutout`, animated `captionBar`) and a screen-corner-derived minimum gap (`NavigationBar`: `min(R × 0.25, 21.dp)`, `0.dp` if `R` unknown; `FloatingNavigationBar`: `(R × 0.38).coerceIn(12.dp, 28.dp)`, fallback `21.dp`).
- Defaults: `NavigationBarDefaults.ItemHeight = 56.dp`, `NavigationBarDefaults.BottomPadding = 8.dp` (max height compaction above large insets).
