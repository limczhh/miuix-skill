# Bars, Scroll, Refresh, Pagers, and Navigation Chrome

Inspect pinned `0.9.5-rc06` `.kt` source and `docs/demo/` or `example/` (plus `docs/components/basic/...`) via Raw URL or local checkout for full signatures and implementation details; this reference maps nested-scroll topologies, inset flags, pager edge ownership, and parameter spelling traps.

Contents: [TopAppBar](#top-app-bar-and-scrollbehavior) · [PullToRefresh & overscroll](#pulltorefresh-and-overscroll) · [ScrollBars](#scrollbars) · [TabRow & Pager](#tabrow-and-pager) · [BreadcrumbBar](#breadcrumbbar) · [Cards & SmallTitle](#cards-and-smalltitle) · [NavigationBar & Floating](#navigationbar-and-floatingnavigationbar)

## Top App Bar and ScrollBehavior

Doc: `docs/components/basic/topappbar.md`, demo: `docs/demo/TopAppBarDemo.kt`, source: `miuix-ui/.../basic/TopAppBar.kt`.

- `TopAppBar` / `SmallTopAppBar` take `title: String`, nullable `scrollBehavior: ScrollBehavior?`, and `RowScope` actions. `TopAppBar(expandable = false)` keeps a compact title visible at rest; `SmallTopAppBar` is the pinned compact form (no `largeTitle` parameter). Both expose `centerObstructionStart` for reserving space against a centered overlay such as a collapsed rail (`TopAppBarDefaults.TitleControlSpacing = 12.dp`).
- **Low-level `TopAppBarLayout`**: Public in `top.yukonga.miuix.kmp.basic` when custom `titleBlurRadius` is needed without adopting `GlassTopAppBar` (inspect exact required params in `TopAppBar.kt`). Read `titleAlpha` in its deferred callback.
- **Top insets & background**: Both ordinary layouts apply `.background(color)` **before** `.windowInsetsPadding(WindowInsets.systemBars.only(WindowInsetsSides.Top))`. `defaultWindowInsetsPadding = false` only disables **horizontal** display-cutout/navigation-bar padding; the internal top system-bar inset stays active unless already consumed by an ancestor.
- **Collapsing behavior (`MiuixScrollBehavior`)**: The scrollable child must attach `scrollBehavior.nestedScrollConnection` (note `topappbar.md` connects `.nestedScroll(...)` directly without redundant `.overScrollVertical()`). `TopAppBarState` exposes `overscrollOffset: Float`, `visualContentOffset: Float`, and snapshot-backed `heightOffsetLimit`. Note `GlassTopAppBar` takes `modifier` (outer frame) + `contentModifier` (inner title/controls) and does **not** accept `visualContentOffset`; its `BandOverhang` is `10.dp`.

```kotlin
val scrollBehavior = MiuixScrollBehavior()
Scaffold(topBar = { TopAppBar(title = "Home", scrollBehavior = scrollBehavior) }) { innerPadding ->
    LazyColumn(
        modifier = Modifier.fillMaxSize().scrollEndHaptic().overScrollVertical().nestedScroll(scrollBehavior.nestedScrollConnection),
        overscrollEffect = null, // When using explicit overScrollVertical / custom overscroll
        contentPadding = innerPadding,
    ) { /* Content */ }
}
```

## PullToRefresh and Overscroll

Doc: `docs/components/basic/pulltorefresh.md`, utility guide: `docs/guide/utils.md`.

Choose **one** top-bar integration topology — never attach `scrollBehavior.nestedScrollConnection` in both `PullToRefresh` and the inner list:

```kotlin
// Topology A: PullToRefresh coordinates topAppBarScrollBehavior directly
PullToRefresh(
    isRefreshing = isRefreshing,
    onRefresh = onRefresh,
    contentPadding = innerPadding,
    topAppBarScrollBehavior = scrollBehavior,
) {
    LazyColumn(contentPadding = innerPadding) { /* Do NOT attach scrollBehavior.nestedScrollConnection here */ }
}

// Topology B: List/helper owns both overScrollVertical bridge and nestedScrollConnection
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

- `PullToRefreshState` owns drag, indicator, threshold (`rememberPullToRefreshState(refreshThreshold = 0.25f)` default), and completion motion. `onPullProgress` reports full-range `fullDragProgress` (`0f..1f`), including completion animations. Hoist `isRefreshing` logically; do not derive it from overscroll pixels.
- **`Modifier.overScrollVertical` & `Modifier.scrollEndHaptic`** (`top.yukonga.miuix.kmp.utils`):
  - `Modifier.overScrollVertical(onOffsetChanged: ((Float) -> Unit)? = null, isEnabled: () -> Boolean = { true })` (plus `overScrollHorizontal`, `overScrollOutOfBound`; param is `onOffsetChanged`, NOT `onOverscroll`). Reports pixel-coalesced damped offset including spring rebound and zero reset.
  - `Modifier.scrollEndHaptic(hapticFeedbackType: HapticFeedbackType = HapticFeedbackType.TextHandleMove)` triggers haptic feedback when flung to list boundaries. Note theme-provided `LocalOverscrollFactory` (`MiuixOverscrollFactory`) is separate from explicit overscroll modifiers; pass `overscrollEffect = remember { MiuixOverscrollEffect(clipToBounds = false) }` (e.g. on a `LazyRow`) when cross-axis shadows must extend beyond the container bounds (default `clipToBounds = true`; Compose still clips along the scroll axis).

## ScrollBars

Source: `miuix-ui/.../basic/ScrollBar.kt` (no dedicated doc; see `example/shared/.../SettingsPage.kt`, `MainPage.kt`).

- `VerticalScrollBar`, `HorizontalScrollBar`, `Modifier.verticalScrollBar`, and `Modifier.horizontalScrollBar` (`top.yukonga.miuix.kmp.basic`) require `@OptIn(ExperimentalScrollBarApi::class)` (`top.yukonga.miuix.kmp.interfaces`).
- `rememberScrollBarAdapter(scrollState: ScrollableState, reverseLayout = false)` supports `ScrollState`, lazy list/grid/staggered-grid, `PagerState`, and custom `ScrollIndicatorState`. Prefer the modifier wrappers on containers when possible (`reverseLayout` on modifier is compatibility-only).
- Default touch target is `ScrollBarDefaults.TouchTargetWidth = 24.dp` (`ScrollBarColors` via `ScrollBarDefaults.scrollBarColors()`); pass `trackPadding = contentPadding` so the bar stays outside padded/header/footer areas as a sibling overlay, and pass `interactive = false` for a non-interactive scroll indicator (`isFadeEnabled = false, interactive = false` is also built into `ListPopupColumn`, `OverlayDropdownDialog`/`WindowDropdownDialog`, and scrollable `GlassPopupSurface`).

## TabRow and Pager

Doc: `docs/components/basic/tabrow.md` (`TabRow.kt`, `.basic`) and `docs/guide/utils.md` (`PagerGestureUtils.kt`, `top.yukonga.miuix.kmp.utils`).

- **Controlled tabs (watch param asymmetry)**: Ordinary `TabRow` and `TabRowWithContour` take **`selectedTabIndex` / `onTabSelected`**, whereas Glass `GlassTabRow` / `GlassScrollableTabRow` / `GlassSegmentedTabRow` take **`selectedIndex` / `onSelect`**. `TabRow` positions its selected background directly from `selectedTabIndex` (list reveal animates); `TabRowWithContour` animates its indicator with a 200 ms linear tween; both derive widths from live measured space. Neither commits an optimistic index in `onTabSelected`. Inside blurred bars, `TabRowDefaults.tabRowColors(backgroundColor = Color.Transparent)` clears the strip fill without altering selected/text roles.
- **`PagerGestureUtils`**: `PagerInterceptionMode` only has `Native` and `CrossAxis` (raw `Int` overload resolves invalid ordinals to `Native`). `CrossAxis` requires **all four** coordinated settings on `HorizontalPager` + modifier:

```kotlin
val flingBehavior = PagerDefaults.flingBehavior(state = pagerState, snapAnimationSpec = PagerNavigationSpringSpec)
HorizontalPager(
    state = pagerState,
    modifier = Modifier.pagerGestureOverride(pagerState = pagerState, flingBehavior = flingBehavior, mode = PagerInterceptionMode.CrossAxis),
    userScrollEnabled = false, // Must restore true when switching back to Native or disabling override
    overscrollEffect = null,   // Suppresses MiuixOverscrollFactory horizontal translation at first/last page edge
    flingBehavior = flingBehavior,
    pageNestedScrollConnection = PagerGestureNestedScrollConnection,
) { page -> /* Content */ }
```

- Programmatic spring snap is available via `pagerState.springAnimateToPage(index)`. `pagerGestureOverride` also preserves `pageLeft`/`pageRight` accessibility semantics when `userScrollEnabled = false`. Do not import internal `pagerNonTouchScroll` or `OverscrollMotionNode`.

## BreadcrumbBar

Doc: `docs/components/basic/breadcrumbbar.md` (`BreadcrumbBar.kt`): pass optional Compose Foundation `LazyListState` (separate from page vertical list state). Callback reports item index only.

## Cards and SmallTitle

Doc: `docs/components/basic/card.md`, `smalltitle.md`:
- `Card` has static and clickable/long-press overloads (**no** `shape`, `elevation`, or `border` parameters — use `cornerRadius: Dp`, `insideMargin: PaddingValues`, `colors: CardColors = CardDefaults.defaultColors()`, and named `onClick` / `onLongPress` / `pressFeedbackType` / `showIndication` / `holdDownState` for interaction). For cards inside Glass sheets/dialogs, use [`GlassCard`](glass-and-blur.md#glass-overlays-and-glasscard).
- Pinned defaults: `CardDefaults.CornerRadius = 16.dp`, `CardDefaults.InsideMargin = PaddingValues(0.dp)`, `SmallTitleDefaults.InsideMargin = PaddingValues(28.dp, 8.dp)`.

## NavigationBar and FloatingNavigationBar

Doc: `docs/components/basic/navigationbar.md` (`NavigationBar.kt`):
- Designed for **2–5 items**; `NavigationBarItem` is a `RowScope` extension (`NavigationBar { NavigationBarItem(...) }`), whereas `FloatingNavigationBarItem` is a top-level composable inside `FloatingNavigationBar`. Both take **`icon: ImageVector` and `label: String`** (not `itemIcon`! Cache `MiuixIcons.Symbol.<Name>.toImageVector()` via `remember` when supplying symbols) and place `colors` before optional `badge` (use named `badge = { Badge { ... } }` if omitting `colors`). Note `NavigationRailItem` (`NavigationRail.kt`) also uses `icon: ImageVector, label: String` and has no `colors` parameter.
- Put `FloatingNavigationBar` in `Scaffold.bottomBar` (not an arbitrary overlay box). Watch parameter spelling **`horizontalOutSidePadding`** (capital `S`, applied for `Alignment.Start` / `Alignment.End`). When `defaultWindowInsetsPadding = true` (default), `NavigationBar`, `FloatingNavigationBar`, and `GlassNavigationBar` share unified bottom inset spacing (minimum `24.dp`, covering `navigationBars`, `displayCutout`, and animated `captionBar`) plus horizontal cutout/nav-bar padding. `NavigationBarDefaults.ItemHeight` is `56.dp`, and `NavigationBarDefaults.BottomPadding` (`8.dp`) is the maximum item-height compaction applied to fixed-height `NavigationBarItem` rows above large bottom insets.
