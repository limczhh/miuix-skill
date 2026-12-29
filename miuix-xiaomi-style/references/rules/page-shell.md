# Page Shell and Navigation Rules

Mandatory architecture rules for hosts, navigation, bars, pagers, insets, scroll/refresh, and blur/Glass.
API parameters and Defaults live in `miuix-components`.

Contents: [hosts & wrappers](#page-hosts-and-shared-wrappers) · [greenfield shell](#greenfield-app-shell-invariants) · [top bar](#standard-top-app-bar) · [routes & back](#routes-and-back) · [nav & adaptive](#navigation-and-adaptive-layout) · [tabs & pagers](#tabs-and-pagers) · [insets & status bar](#insets-and-content-padding) · [scroll & refresh](#scroll-refresh-and-haptics) · [blur & Glass](#blur-and-glass) · [validation](#validation)

## Page Hosts and Shared Wrappers

- Keep **1 route owner** and **1 primary vertical scroll owner** per page boundary.
- Nest shell + page `Scaffold`s only when shell owns navigation/global overlays and page owns its bar/popup lifetime.
- Secondary settings/list/detail pages use a page `Scaffold` + adaptive `TopAppBar` + back action + scroll container.
- Place bars, FAB/toolbar, and `Snackbar` hosts in their `Scaffold` slots. Separate popup windows need local feedback if covered.
- Reuse shared page wrappers; consume passed `PaddingValues` and shared `ScrollBehavior` instead of creating parallel owners.

## Greenfield App Shell Invariants

Follow [App shell & navigation](../app-shell-and-navigation.md) before page details:
- Use **1 shell-owned selection coordinator** + **1 `HorizontalPager`** for peer pages.
- Use **1 root `NavDisplay`** stack for secondary routes (`bottomBar` switches destinations, never pushes a route).
- Each pager page owns its vertical scroll container; never put all destinations inside one shared list.
- Keep shell `Scaffold(containerColor = Color.Transparent)` when content paints the full-window backdrop.
- `FloatingNavigationBar` wrapper handles alignment/width only — **MUST NOT** paint a rectangular background or clip.
- Apply shell `innerPadding` once at the pager/content boundary so the background extends behind floating chrome.
- Keep selection/route state above ordinary/Glass/rail branches; render one active interactive surface per role.

## Standard Top App Bar

- Scrollable settings, list, and detail pages **MUST** use a scroll-aware adaptive bar in `Scaffold.topBar`.
- Compact windows collapse a `largeTitle`; wide windows keep a compact title.
- Share **1 `MiuixScrollBehavior`** between bar and content/refresh owner.
- Standard bars **MUST** participate in backdrop blur (or solid `surface` when off/unsupported); avoid double blur with `GlassTopAppBar`.
- Bar background **MUST** cover the top system-bar inset too.
- Secondary pages wire back action to the navigator; root pages omit it. Bare static bars need a justified basis.

## Routes and Back

- Use typed serializable routes; pass arguments cleanly (no temporary globals).
- Mutate back stack through one navigator preventing duplicate consecutive pushes and protecting root validity.
- Dismiss local popups, search, and IME before popping routes. Keep "back to first tab" in the shell coordinator.
- Replace/pop onboarding routes cleanly. Keep transitions/predictive back in the existing host.

## Navigation and Adaptive Layout

- Persistent bottom bars, floating bars, and rails share **one** selection state across compact/wide resize.
- Floating navigation spacing: **`12.dp`** horizontal (`FloatingNavigationBarDefaults.ItemSpacing` in `NavigationBar.kt`; no extra `Spacer` if component provides item spacing).
- Compute compact vs wide in **1 shared helper**: `width >= 840.dp`, or `width >= 600.dp` when `height/width < 1.2` (`AdaptiveUtils.kt`).
- Re-evaluate on resize; keep scrolling/inputs usable inside centered max-width bodies.
- `GlassNavigationRail` is a full-space overlay morphing to a top capsule: coordinate clearance from its single rail state (`MinTopInset = 8.dp`, respects parent `windowInsetsPadding`), keep outside recording.

## Tabs and Pagers

- Put page tabs / `bottomContent` in the top bar bottom slot or fixed header boundary (`12.dp` horizontal gutter; add **`8.dp` bottom padding** when the child has no extra bottom margin — combines with the page content's `4.dp` top `Spacer` for a `12.dp` visual gap; do not double up) (Skill 选择; upstream `GlassPage.kt` uses `12.dp`).
- Use transparent unselected fill inside blurred bars. Keep per-tab scroll/filter state independent.
- **Peer-page switch motion**: **2 pages -> `EaseInOut` (`~300 ms`)**; **3+ pages -> direct switch** via one shared coordinator (Skill 选择; `AppContent.kt` uses `springAnimateToPage`).
- **Intent lock**: synchronously set `selectedIndex` + `isNavigating = true` during programmatic snap.
- When unlocked, sync `selectedIndex` from **`currentPage`** (never predictive `targetPage`).
- Release lock on completion, cancellation, or swipe takeover; stale cancelled jobs must not unlock newer requests.
- Set `HorizontalPager(overscrollEffect = null)` while preserving child vertical overscroll/refresh.

## Insets and Content Padding

- Combine host, page, and system-safe padding in **1 shared helper**: take `max` of overlapping edges, add non-overlapping slots + extras.
- **Consume once** at the primary scroll/content boundary (`12.dp` bottom room for standalone scroll pages; `pageContentPadding` in `PullToRefreshPage.kt`, `NavigateTestPage.kt`).
- Add a **`4.dp` top `Spacer`** at the start of every page's content area (pairs with the `8.dp` top-bar `bottomContent` gap to equal `12.dp`) (Skill 选择).
- Do not hardcode status/navigation bar heights; test cutouts, caption bars, and IME avoidance.
- **Status-bar background ownership**: bar background **MUST** extend behind status bar; title/controls stay inside safe top insets.
- Check status-bar icon contrast across expanded, collapsed, rebound, and effects-off states.

## Scroll, Refresh, and Haptics

- **Default list-owned chain**: scroll-end haptic -> `overScrollVertical` -> **1** app-bar `nestedScrollConnection` on the list.
- Leave `PullToRefresh` app-bar behavior `null` in list-owned mode. **Never attach `nestedScrollConnection` in both places.**
- Keep `isRefreshing`, indicator state, scroll position, collapse fraction, and visual rebound separate.
- Prevent duplicate active refresh triggers; localize refresh labels. Do not stack conflicting overscroll effects.

## Blur and Glass

- Resolve runtime shader support and user blur preference in one owner; keep background sampling vs foreground transition blur distinct.
- Standard blurred bar: dedicated sibling layer behind transparent bar (`25f` blur, `surface` `0.8f` alpha; floating: `surfaceContainer` `0.6f`; `AppContent.kt` `NavigationBar`).
- Never record a sampling surface, popup host, or scrim inside its own `Backdrop`; keep an opaque fill inside recorded scenes.
- Never use `alpha = 0f` or `0f` radius as a universal off switch — check each component's fallback contract in `miuix-components`.

## Validation

Inspect routes/back stack, rapid pager clicks, compact/wide resize, cutouts/IME/RTL, light/dark/effects-off, and scroll/refresh/rebound.
Separate source inspection and compilation from rendered/runtime proof.
