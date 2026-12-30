# App Shell and Navigation Composition

Multi-destination app shell guide (`NavDisplay` + `HorizontalPager` + bottom/floating bar/rail) and tab-to-pager wiring.
Enforce [Greenfield invariants](rules/page-shell.md#greenfield-app-shell-invariants); verify imports via `miuix-components`.

Contents: [default shell architecture](#default-shell-architecture) · [route vs selection](#route-vs-destination-selection) · [shell skeleton](#shell-scaffold-skeleton) · [selection coordinator](#selection-coordinator-and-tab-binding) · [expansion transitions](#route-container-expansion) · [first-pass delivery](#first-pass-implementation-and-acceptance)

## Default Shell Architecture

For 2–5 peer destinations + secondary pushed detail routes:

```text
AppTheme
└── AppRoot
    └── NavDisplay<Route>                         route stack owner (serializable NavBackStack)
        ├── Route.Shell
        │   └── AppShell                          persistent peer-destination owner
        │       └── Scaffold (Transparent container)
        │           ├── content Box (full-window surface / backdrop)
        │           │   └── HorizontalPager       receives innerPadding once; overscrollEffect = null
        │           │       └── DestinationPage   full-size sibling, owns its vertical scroll / page Scaffold
        │           └── bottomBar
        │               └── FloatingNavigationBar (or NavigationBar / wide-window Rail)
        └── Route.Detail(...)                      pushed secondary route + page Scaffold + onBack
```

*(Relation to upstream `Example`: `AppContent` adds an outer global-overlay `Scaffold` around `NavDisplay` + adaptive compact/wide chrome; omit outer wrappers until the product needs cross-bar global overlays or wide-screen rail morphing.)*

## Route vs Destination Selection

- **`Route` (stack identity)**: `@Serializable sealed interface Route : NavKey` (`Shell`, `Detail(id)`). Detail opens call `backStack.add(Route.Detail(id))` (preventing duplicate pushes). Pop handles local overlays first, then `Detail -> Shell`.
- **`Destination` (pager identity)**: `enum class Destination` (`Home`, `Library`, `Settings`).
  Bottom/rail taps mutate the shell selection coordinator, **never** `backStack.add(...)`.
- Use `rememberNavBackStack<Route>(Route.Shell)` with `@Serializable` keys when process-death restoration is required.

## Shell Scaffold Skeleton

Exact Miuix imports verified at `v0.9.5-rc08` (`Route` is `@Serializable sealed interface Route : NavKey` with `Shell` and `Detail(val id: String)`; `Destination` is an app enum carrying `label: String` and cached `icon: ImageVector`).

```kotlin
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.consumeWindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.pager.HorizontalPager
import androidx.compose.foundation.pager.PagerState
import androidx.compose.foundation.pager.rememberPagerState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.Stable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.runtime.snapshotFlow
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.CoroutineStart
import kotlinx.coroutines.Job
import kotlinx.coroutines.flow.distinctUntilChanged
import kotlinx.coroutines.launch
import top.yukonga.miuix.kmp.basic.FloatingNavigationBar
import top.yukonga.miuix.kmp.basic.FloatingNavigationBarItem
import top.yukonga.miuix.kmp.basic.Scaffold
import top.yukonga.miuix.kmp.nav.core.NavDisplay
import top.yukonga.miuix.kmp.nav.core.rememberNavBackStack
import top.yukonga.miuix.kmp.theme.MiuixTheme
import top.yukonga.miuix.kmp.utils.springAnimateToPage

@Composable
fun AppRoot() {
    val backStack = rememberNavBackStack<Route>(Route.Shell)
    NavDisplay(
        backStack = backStack,
        modifier = Modifier.fillMaxSize(),
        onBack = { if (backStack.size > 1) backStack.removeLastOrNull() },
    ) {
        entry<Route.Shell> {
            AppShell(
                onOpenDetail = { id ->
                    val next = Route.Detail(id)
                    if (next !in backStack) backStack.add(next)
                },
            )
        }
        entry<Route.Detail> { route ->
            DetailPage(id = route.id, onBack = { if (backStack.size > 1) backStack.removeLastOrNull() })
        }
    }
}

@Composable
fun AppShell(onOpenDetail: (String) -> Unit) {
    val destinations = remember { Destination.entries }
    val pagerState = rememberPagerState(pageCount = { destinations.size })
    val selection = rememberShellSelection(pagerState)

    Scaffold(
        modifier = Modifier.fillMaxSize(),
        containerColor = Color.Transparent,
        contentWindowInsets = WindowInsets(0),
        bottomBar = {
            Box(Modifier.fillMaxWidth()) {
                // Wrapper stays transparent/unclipped; FloatingNavigationBar owns shape & default surfaceContainer fill.
                FloatingNavigationBar {
                    destinations.forEachIndexed { index, destination ->
                        FloatingNavigationBarItem(
                            selected = selection.selectedIndex == index,
                            onClick = { selection.select(index) },
                            icon = destination.icon,
                            label = destination.label,
                        )
                    }
                }
            }
        },
    ) { innerPadding ->
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(MiuixTheme.colorScheme.surface), // Record backdrop here when bar samples page
        ) {
            HorizontalPager(
                state = pagerState,
                modifier = Modifier
                    .fillMaxSize()
                    .padding(innerPadding)
                    .consumeWindowInsets(innerPadding),
                overscrollEffect = null, // Fixed horizontal page edge; child lists keep vertical overscroll
            ) { index ->
                when (destinations[index]) {
                    Destination.Home -> HomePage(onOpenDetail = onOpenDetail)
                    Destination.Settings -> SettingsPage()
                }
            }
        }
    }
}
```

## Selection Coordinator and Tab Binding

One application coordinator drives both peer bottom/rail nav and header `TabRow` / `GlassTabRow` / `GlassScrollableTabRow` / `GlassSegmentedTabRow` + `HorizontalPager`:

```kotlin
@Stable
class ShellSelectionCoordinator(
    private val pagerState: PagerState,
    private val scope: CoroutineScope,
) {
    var selectedIndex by mutableIntStateOf(pagerState.currentPage)
        private set
    var isNavigating by mutableStateOf(false)
        private set

    private var generation = 0
    private var activeJob: Job? = null

    fun select(target: Int) {
        if (target !in 0 until pagerState.pageCount) return
        val token = ++generation
        activeJob?.cancel()
        selectedIndex = target // Synchronous update before coroutine launch
        isNavigating = true
        val job = scope.launch(start = CoroutineStart.LAZY) {
            try {
                if (pagerState.pageCount == 2) {
                    pagerState.springAnimateToPage(target)
                } else {
                    pagerState.scrollToPage(target)
                }
            } finally {
                if (token == generation) { // Stale cancelled job cannot clear newer lock
                    isNavigating = false
                    selectedIndex = pagerState.currentPage
                    activeJob = null
                }
            }
        }
        activeJob = job
        job.start()
    }

    fun onUserSwipeTakeover() {
        generation++
        activeJob?.cancel()
        activeJob = null
        isNavigating = false
        selectedIndex = pagerState.currentPage
    }

    fun syncFromCurrentPage(currentPage: Int) {
        if (!isNavigating) selectedIndex = currentPage
    }
}

@Composable
fun rememberShellSelection(pagerState: PagerState): ShellSelectionCoordinator {
    val scope = rememberCoroutineScope()
    val coordinator = remember(pagerState, scope) { ShellSelectionCoordinator(pagerState, scope) }
    LaunchedEffect(pagerState, coordinator) {
        snapshotFlow { pagerState.currentPage }
            .distinctUntilChanged()
            .collect { coordinator.syncFromCurrentPage(it) }
    }
    LaunchedEffect(pagerState, coordinator) {
        snapshotFlow { pagerState.isScrollInProgress }
            .distinctUntilChanged()
            .collect { scrolling ->
                if (scrolling && coordinator.isNavigating && pagerState.currentPage != coordinator.selectedIndex) {
                    // User drag interrupts programmatic jump cleanly
                    coordinator.onUserSwipeTakeover()
                }
            }
    }
    return coordinator
}
```

- **Why this matters**: `GlassSegmentedTabRow` settles its indicator toward `selectedIndex` on release, while `currentPage` lags early and `targetPage` oscillates during drags.
  The intent lock stops backward indicator snap (`0 -> 1 -> 0`) and swipe oscillation.
  (Skill 选择: for strict ~300 ms `EaseInOut` on 2-page tabs instead of `AppContent.kt` `springAnimateToPage`, use `animateScrollToPage(target, tween(300, easing = FastOutSlowInEasing))`.)
- Bind tabs / `bottomContent` to the shared coordinator (`padding(horizontal = 12.dp)` plus `bottom = 8.dp` only if the child has no extra bottom margin).
  Watch parameter asymmetry (`selectedTabIndex`/`onTabSelected` on ordinary vs `selectedIndex`/`onSelect` on Glass).
- On tab removal/reordering, reconcile by stable page identity, cancel active requests, and update index before rendering.

## Route Container Expansion

Use `miuix-nav`'s `NavTransitions.Expansion` + `Modifier.navTransitionSource(...)` when a card expands smoothly into a pushed detail destination.
Verify exact signatures and `enableCornerClip` rules in `miuix-components/references/miuix-nav.md`.

## First-Pass Implementation and Acceptance

Build in order:
(1) typed `Route` + `NavDisplay` → (2) transparent `AppShell` `Scaffold` + `HorizontalPager` → (3) `FloatingNavigationBar` in `bottomBar` → (4) `SelectionCoordinator` + `overscrollEffect = null` → (5) page bars/insets → (6) detail routes & rail → (7) blur/Glass polish.

First pass must deliver **real routes, real shell host, compilable placeholder pages, and coordinator helpers**.
Accept only after verifying: no indicator bounce, swipe takeover sync, continuous background behind floating bar, single back pop, resize continuity, and RTL/large-text/IME/blur-off rendering.
