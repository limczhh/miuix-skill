# Layout, Top Bar, Gesture, and Content Patterns

Placement and diagnostic patterns for standalone scrolling pages, status-bar background extension, scroll/refresh chains, grouped cards, and overlays.
Demos: `docs/demo/src/commonMain/kotlin/TopAppBarDemo.kt`, `example/shared/src/commonMain/kotlin/SettingsPage.kt`.

Contents: [top bar & status bar](#top-bar-and-status-bar-composition) · [gesture diagnosis](#gesture-dynamics-diagnosis) · [content & overlays](#content-and-overlay-composition)

## Top Bar and Status-Bar Composition

Implements [Standard top app bar](rules/page-shell.md#standard-top-app-bar) and [Insets & status-bar background](rules/page-shell.md#insets-and-content-padding).
Minimal runnable skeleton using pure Miuix `0.9.5-rc07` APIs (no custom wrappers required):

```kotlin
val scrollBehavior = MiuixScrollBehavior()
Scaffold(
    topBar = {
        TopAppBar(
            title = "Settings",
            scrollBehavior = scrollBehavior,
            navigationIcon = {
                IconButton(onClick = onBack) {
                    Icon(
                        painter = rememberSymbolPainter(MiuixIcons.Symbol.Back),
                        contentDescription = "Back",
                    )
                }
            },
        )
    },
) { paddingValues ->
    LazyColumn(
        modifier = Modifier
            .fillMaxSize()
            .nestedScroll(scrollBehavior.nestedScrollConnection),
        contentPadding = paddingValues,
    ) {
        item { Spacer(Modifier.height(4.dp)) } // 4.dp top spacer (Skill 选择)
        item { SmallTitle(text = "General") }
        item {
            Card(modifier = Modifier.fillMaxWidth().padding(horizontal = 12.dp).padding(bottom = 12.dp)) {
                SwitchPreference(checked = enabled, onCheckedChange = { enabled = it }, title = "Enable")
                OverlayDropdownPreference(
                    items = modes,
                    selectedIndex = mode,
                    onSelectedIndexChange = { mode = it },
                    title = "Mode",
                    enabled = enabled,
                )
            }
        }
    }
}
```

- **Blurred bar variant**: see `example/shared/src/commonMain/kotlin/SettingsPage.kt` and `MainPage.kt` for sibling-layer backdrop recording (`rememberLayerBackdrop`).
- **Status-bar extension**: keep the bar background frame unpadded on top; apply safe top insets only to foreground title/controls (details in `miuix-components/references/bars-scroll-and-navigation.md`).
- **Expanded search**: follow [Search rules](rules/settings-and-overlays.md#search). **Glass shells**: see [Glass adoption](glass-adoption.md).

## Gesture Dynamics Diagnosis

Implements [Scroll rules](rules/page-shell.md#scroll-refresh-and-haptics) and [Tabs & pagers](rules/page-shell.md#tabs-and-pagers).
Trace: `primary scroll -> app-bar/refresh nestedScroll -> overscroll & spring -> visual consumers -> refresh`.

```text
Default List-owned:   TopAppBar(behavior) + PullToRefresh(no behavior) -> list(overscroll -> behavior)
Compat Wrapper-owned: TopAppBar(behavior) + PullToRefresh(behavior)    -> list(no bar connection)
```

| Symptom | Likely root cause | Inspect first |
|---|---|---|
| Bar collapses twice or skips | Duplicate app-bar connection | Wrapper vs inner list modifiers |
| Refresh & bar consume each other | Wrong connection order/owner | `PullToRefresh` args vs list chain |
| Header snaps on rebound release | Missing damped/spring frames | Overscroll callback through zero reset |
| Spinner ends, content stays offset | Refresh & overscroll state mixed | `isRefreshing` vs `overscrollOffset` |
| Pager, list & tabs fight | Direction/active-page ownership | Pager & vertical child nested-scroll chains |
| Tab bounces back on drag | Intent mixed with `currentPage`/`targetPage` | Coordinator lock & `currentPage` sync |
| First/last pager edge slides | Unwanted horizontal overscroll | `HorizontalPager(overscrollEffect = null)` |
| Reorder drag closes sheet | Competing drag & sheet dismiss | Sheet `enableNestedScroll` & drag handle |
| Touch works, wheel/trackpad breaks | Input-path-specific handling | `PagerGestureUtils` via `miuix-components` |

## Content and Overlay Composition

Implements [Grouped content cards](rules/design-system.md#grouped-content-cards) and [Settings & overlays](rules/settings-and-overlays.md):

- **Body shape**: `SmallTitle` + `Card` (small fixed groups) · keyed `LazyColumn` · `Column.verticalScroll` (small forms) · `SearchBar` / `GlassSearchOverlay` (search) · `GlassCard` (inside Glass sheets/dialogs).
- **Sort menu in top bar**: `TopAppBar(actions = { OverlayIconDropdownMenu(entry = sortEntry, ...) { ... } })` — see `docs/demo/src/commonMain/kotlin/OverlayIconDropdownMenuDemo.kt`.
- **Grid / card stream**: `LazyVerticalGrid(columns = GridCells.Adaptive(160.dp), contentPadding = paddingValues, horizontalArrangement = Arrangement.spacedBy(12.dp), verticalArrangement = Arrangement.spacedBy(12.dp))` with keyed items.
- **Mutually exclusive popup state** (keep composed with `show`; see `miuix-components/references/overlays-and-windows.md`):

```kotlin
private enum class ActiveOverlay { EditName, DeleteConfirm }
var activeOverlay by remember { mutableStateOf<ActiveOverlay?>(null) }
var nameDraft by remember { mutableStateOf(savedName) }

OverlayDialog(
    show = activeOverlay == ActiveOverlay.EditName,
    title = "Edit name",
    onDismissRequest = { activeOverlay = null },
    onDismissFinished = { nameDraft = savedName },
) {
    Column(verticalArrangement = Arrangement.spacedBy(16.dp)) {
        // Editor content
        Row(horizontalArrangement = Arrangement.spacedBy(20.dp)) {
            TextButton(text = "Cancel", onClick = { activeOverlay = null }, modifier = Modifier.weight(1f))
            TextButton(
                text = "Confirm",
                onClick = { onSave(nameDraft); activeOverlay = null },
                colors = ButtonDefaults.textButtonColorsPrimary(),
                modifier = Modifier.weight(1f),
            )
        }
    }
}
```
