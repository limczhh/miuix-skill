# Controls, Inputs, Preferences, and Menus

Inspect pinned `0.9.5-rc08` `.kt` source and `docs/demo/` for full signatures.

Contents: [buttons](#buttons-and-floating-actions) · [TextField](#textfield) · [progress](#progress-indicators) · [controls & pickers](#selection-controls-and-pickers) · [search](#searchbar-inputfield-and-searchclearbutton) · [family picker](#choose-a-preference-or-menu-family) · [demo index](#preference-and-menu-demos) · [contracts](#preference-and-menu-contracts)

## Buttons and Floating Actions

- `Button` / `TextButton` (`top.yukonga.miuix.kmp.basic`, demo `ButtonDemo.kt`):
  - `ButtonDefaults` owns **both**: `buttonColors(color = ...)` / `buttonColorsPrimary()`, `textButtonColors()` / `textButtonColorsPrimary()`.
  - Parameter is `color` (not `containerColor`); no `TextButtonDefaults`.
- `IconButton` (demo `IconButtonDemo.kt`): button semantics, 40 dp default touch target.
- `FloatingActionButton` / `FloatingToolbar` (demos `FloatingActionButtonDemo.kt`, `FloatingToolbarDemo.kt`):
  - Place in `Scaffold` slots so Snackbar clearance applies.
  - `FloatingActionButton` defaults `containerColor` to `primary`, content to `onSurface`; pass `Icon(tint = MiuixTheme.colorScheme.onPrimary)` when needed.

## TextField

Doc: `docs/components/basic/textfield.md` · Demo: `docs/demo/src/commonMain/kotlin/TextFieldDemo.kt`.

- No `placeholder`, `isError`, or `supportingText` parameter; compose validation externally.
- Use `TextField(state = rememberTextFieldState(...))` (`androidx.compose.foundation.text.input.rememberTextFieldState`). Value-based overloads are deprecated.

```kotlin
val state = rememberTextFieldState()
TextField(
    state = state,
    label = "Name",
    useLabelAsPlaceholder = true,
    lineLimits = TextFieldLineLimits.SingleLine,
)
```

## Progress Indicators

Doc: `docs/components/basic/progressindicator.md` · Demo: `docs/demo/src/commonMain/kotlin/ProgressIndicatorDemo.kt`.

- Both `LinearProgressIndicator` and `CircularProgressIndicator` support `progress: () -> Float` (draw-phase read), static `Float`, and nullable indeterminate.

## Selection Controls and Pickers

- `Switch` (`SwitchDemo.kt`): thumb drag uses `folmeSpring` with drag-cancellation arbitration.
- `Checkbox` (`CheckboxDemo.kt`): supports both `checked: Boolean` / `onCheckedChange` and tri-state `ToggleableState` / `onClick` (`CheckboxPreference` takes `checked`).
- `RadioButton` (`RadioButtonDemo.kt`).
- `Slider` / `VerticalSlider` / `RangeSlider` (`SliderDemo.kt`): support tap-to-seek and dragging.
- `NumberPicker` (`NumberPickerDemo.kt`): `visibleItemCount` must be odd and `>= 3` (default `5`); `range` must not be empty; `ItemHeight = 42.dp` (center-to-center spacing).

## SearchBar, InputField, and SearchClearButton

Doc: `docs/components/basic/searchbar.md` · Demo: `docs/demo/src/commonMain/kotlin/SearchBarDemo.kt`.

- `InputField` accepts `color`; outer `SearchBar` does not. Pass `Color.Transparent` only when an ancestor paints/blurs the capsule.
- `SearchClearButton` (`top.yukonga.miuix.kmp.basic`) is publicly exported.
- For editable search with write-back, `onSearch`, or visible wallpaper, use `SearchBar` + `InputField` instead of `GlassSearchOverlay` (see [Glass & blur](glass-and-blur.md#glass-search-and-text-input)).

```kotlin
var query by rememberSaveable { mutableStateOf("") }
var expanded by rememberSaveable { mutableStateOf(false) }

SearchBar(
    inputField = {
        InputField(
            query = query, onQueryChange = { query = it },
            onSearch = { /* Search */ },
            expanded = expanded, onExpandedChange = { expanded = it },
            label = "Search",
        )
    },
    expanded = expanded,
    onExpandedChange = { expanded = it },
) { /* Expanded results */ }
```

## Choose a Preference or Menu Family

| User need | Choose | Why |
|---|---|---|
| Bare control in custom layout | `Switch` / `Checkbox` / `RadioButton` / `Slider` | Caller owns label & containment |
| Complete settings row | `*Preference` (`miuix-preference`) | Owns title/summary/disabled & trailing control (incl. `TextFieldPreference` for single-line settings input) |
| Plain-string selector row | `OverlayDropdownPreference` / `WindowDropdownPreference` | `List<String>` + `selectedIndex` |
| Rich selector row (icon/summary) | `OverlaySpinnerPreference` / `WindowSpinnerPreference` | `DropdownItem`; no `dialogMode` flag |
| Glass selector row | `GlassDropdownPreference` (`miuix-glass`) | Requires `Backdrop` + `Scaffold`; `items`, `entry`, or grouped `entries` |
| Anchored action/choice menu | `*DropdownMenu` (`miuix-preference/.../menu/`) | Triggered from row or `IconButton` anchor |
| Cascading icon submenu | `*IconCascadingDropdownMenu` | Items with `DropdownItem.children` open submenus |

See [Overlays & windows](overlays-and-windows.md) for `Overlay*` (page `Scaffold`) vs `Window*` (standalone window).

## Preference and Menu Demos

All demos live under `docs/demo/src/commonMain/kotlin/` (docs under `docs/components/extended/<lowercase>.md`):

| Component | Demo file |
|---|---|
| `SwitchPreference` / `ArrowPreference` | `SwitchPreferenceDemo.kt`, `ArrowPreferenceDemo.kt` |
| `CheckboxPreference` / `RadioButtonPreference` | `CheckboxPreferenceDemo.kt`, `RadioButtonPreferenceDemo.kt` |
| `SliderPreference` | `SliderDemo.kt` (no standalone `SliderPreferenceDemo.kt`) |
| `TextFieldPreference` | `TextFieldPreferenceDemo.kt` (uses `TextFieldState`, end-aligned single-line input) |
| `OverlayDropdownPreference` / `WindowDropdownPreference` | `OverlayDropdownPreferenceDemo.kt`, `WindowDropdownPreferenceDemo.kt` |
| `OverlaySpinnerPreference` / `WindowSpinnerPreference` | `OverlaySpinnerPreferenceDemo.kt`, `WindowSpinnerPreferenceDemo.kt` |
| `OverlayDropdownMenu` / `WindowDropdownMenu` | `OverlayDropdownMenuDemo.kt`, `WindowDropdownMenuDemo.kt` |
| `OverlayIconDropdownMenu` / `WindowIconDropdownMenu` | `OverlayIconDropdownMenuDemo.kt`, `WindowIconDropdownMenuDemo.kt` |
| `OverlayIconCascadingDropdownMenu` / `WindowIconCascadingDropdownMenu` | `OverlayIconCascadingDropdownMenuDemo.kt`, `WindowIconCascadingDropdownMenuDemo.kt` |

## Preference and Menu Contracts

- **`RadioButtonPreference`**:
  - Hoist `selected` + `onClick`; pass `RadioButtonPreferenceDefaults.radioButtonPreferenceColors()` (no `titleColor`/`summaryColor`).
  - Supports `radioButtonLocation = RadioButtonLocation.Start` / `.End`. Whole row owns selection; do not double-wrap `clickable`.
- **Slots (`startAction`, `endActions`, `bottomAction`)**:
  - `SwitchPreference` / `ArrowPreference` default `endActions` to non-nullable `EmptyEndActions`.
  - `BasicComponent`, `CheckboxPreference`, `RadioButtonPreference`, `SliderPreference` accept nullable `((RowScope.() -> Unit)?) = null`.
  - `enabled = false` disables row clicks and built-in controls; pass `enabled` into custom slot children explicitly.
- **Self-contained Dropdown/Spinner state**:
  - `*DropdownMenu`, `*IconDropdownMenu`, `*DropdownPreference`, and `*SpinnerPreference` own `isDropdownExpanded` internally.
  - Never pass an `expanded` input parameter; use `onExpandedChange` only to observe changes.

```kotlin
var sortIndex by remember { mutableIntStateOf(0) }
val sortEntry = DropdownEntry(
    items = listOf("Name", "Date", "Size").mapIndexed { index, label ->
        DropdownItem(text = label, selected = sortIndex == index, onClick = { sortIndex = index })
    },
)
// Inside SmallTopAppBar actions (requires miuix-icons-symbol & Scaffold popup host):
OverlayIconDropdownMenu(entry = sortEntry, collapseOnSelection = true) {
    Icon(painter = rememberSymbolPainter(MiuixIcons.Symbol.Sort), contentDescription = "Sort")
}
```

- **Cascading & Dropdown models (`DropdownEntry`, `DropdownItem` in `.basic`)**:
  - Regular `@Immutable` classes (manual `equals`/`hashCode`/`copy`/`componentN`), not Kotlin `data class`.
  - Cascading tracks **index position**, so keep item order stable while open.
  - Surface-taking `*IconCascadingDropdownMenu` overloads insert `surface: (@Composable (Shape) -> Modifier)?` right after `entry`.
  - Lower-level `OverlayDropdownPopup` / `OverlayDropdownDialog` / `WindowDropdownPopup` / `WindowDropdownDialog` place `onDismissFinished` **last**.
