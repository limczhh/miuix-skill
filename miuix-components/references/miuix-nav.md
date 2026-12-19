# `miuix-nav` Routing and Transitions

Self-contained Android routing runtime (`0.9.5-rc06`). Not AndroidX Navigation3.
Guide: `docs/guide/miuix-nav.md` · Demo: `docs/demo/src/commonMain/kotlin/NavExpandDemo.kt` · Source: `miuix-nav/.../`.

Contents: [dependency & keys](#dependency-and-route-keys) · [NavDisplay & stack](#navdisplay-and-lifecycle) · [transitions & Expansion](#transitions-expansion-and-back-gestures) · [navigation chrome](#routing-vs-navigation-chrome) · [v1 boundaries](#v1-boundaries)

## Dependency and Route Keys

Add `top.yukonga.miuix.kmp:miuix-nav-android:0.9.5-rc06` (unsuffixed `miuix-nav` only in existing KMP modules).
Apply the **Kotlin Serialization plugin** (`kotlin("plugin.serialization")`) matching your Kotlin version — required by `rememberNavBackStack`.
**JVM target 21**: set `compileOptions` / Kotlin `jvmTarget` to `21` (Java 17 fails with `INLINE_FROM_HIGHER_PLATFORM`).

```kotlin
import kotlinx.serialization.Serializable
import top.yukonga.miuix.kmp.nav.core.NavKey

@Serializable
sealed interface Route : NavKey {
    @Serializable data object Home : Route
    @Serializable data class Detail(val id: String) : Route
}
```

- All keys in `rememberNavBackStack` must be `@Serializable` with unique `toString()` / `contentKey` (duplicate equal keys cannot be pushed twice).
- Non-serializable keys with `navBackStackOf(...)` skip process-death restoration.

## `NavDisplay` and Lifecycle

```kotlin
val backStack = rememberNavBackStack<Route>(Route.Home)

NavDisplay(backStack = backStack, onBack = { backStack.removeLastOrNull() }) {
    entry<Route.Home> { HomeScreen(onOpen = { backStack.add(Route.Detail(it)) }) }
    entry<Route.Detail> { route -> DetailScreen(route.id) }
}
```

- `NavBackStack` supports `add`, `removeLastOrNull`, `removeAt`, and top replacement; `NavController` (`rememberNavController`) wraps `push`/`pop`/`replace`/`popUntil`.
- Entries get per-entry lifecycles (`RESUMED` top, `STARTED` covered, cleared on pop) and `SavedStateHandle`/ViewModel stores (`NavEntryViewModel.kt`).
- **Focus trap**: `NavDisplay` clears focus whenever the top key changes — attach IME/search focus restoration to active entries.

## Transitions, Expansion, and Back Gestures

- **Packages**: `core` (`NavDisplay`, `NavBackStack`, `NavKey`, `NavController`, `NavDisplayEffects`, `LocalNavTransitionScope`), `transition` (`NavTransitions`, `NavMotion`, `NavSwipeDirection`, `navTransitionSource`), `gesture` (`navSwipeDismiss`).
- **Presets**: `MiuixDefault`, `Modal`, `Expansion` / `NavTransitions.expansion(containerColor, cornerRadius, motion)`, `None`. Override per route via `entry(transition = ...)`.
- **Component Expansion (`NavExpandDemo.kt`)**:
  - Attach `Modifier.navTransitionSource(route, cornerRadius, containerColor, ...)` **after outer padding and before surface/background/clip**.
  - Match fill color and single-contour outline; keep `Card` `pressFeedbackType = PressFeedbackType.None` (use `showIndication = true`) so shrink doesn't distort captured bounds.
  - Destination page must paint an opaque background matching the resolved container color; missing live source falls back to `MiuixDefault`.
  - Provide a unique `sourceKey` per source inside the same origin→destination pair if recomposed while covered.

```kotlin
val containerColor = MiuixTheme.colorScheme.surface
val sourceColor = MiuixTheme.colorScheme.surfaceContainer
NavDisplay(backStack = stack, transition = NavTransitions.expansion(containerColor)) {
    entry<Route.Home> {
        Card(
            modifier = Modifier.navTransitionSource(Route.Detail(1), CardDefaults.CornerRadius, sourceColor),
            onClick = { stack.add(Route.Detail(1)) },
        ) { /* Card content */ }
    }
    entry<Route.Detail>(swipeDismiss = NavSwipeDirection.LeftToRight) { detail -> DetailScreen(detail.id) }
}
```

- **`NavDisplayEffects`**: use `rememberNavSystemCornerRadius()` for full-screen hosts; keep `0.dp` on interior multi-pane `NavDisplay`.
- Transitions whose `handlesCornerClip(scope)` is `true` (like `Expansion`) skip `enableCornerClip` automatically while preserving `dimAmount`.
- **`LocalNavTransitionScope.current`**: valid only inside a `NavDisplay` entry (read `isRunning` in composition; read continuous floats in draw/`graphicsLayer`).
- **Swipe-to-dismiss**: opt-in per entry via `entry(swipeDismiss = NavSwipeDirection.LeftToRight)` (physical direction, not RTL-mirrored). Disable (`None`) on nested routes.

## Routing vs Navigation Chrome

`NavigationBar` / `NavigationRail` display destinations and should **not** own a separate back stack.
Keep destination/pager selection above compact/wide branching; use `NavDisplay` for route transitions.

## v1 Boundaries

Single flat stack only: no dialog/sheet scene strategies, no multi-element shared elements, no KSP annotation routing, no `navigateForResult`.
- **Per-tab stack keeping bottom bar**: host a nested `NavDisplay` inside the tab entry with outer `swipeDismiss = None` (`example/shared/src/commonMain/kotlin/NestedNavTestPage.kt`).
- **Result return**: pass a callback or write into shared state above `NavDisplay` before popping.
