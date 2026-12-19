# Overlays, Popups, and Windows

Host/lifecycle rules for Android `Overlay*` vs `Window*` popups (`miuix-ui`; Desktop JVM `miuix-window` is out of scope).
Demos: `docs/demo/src/commonMain/kotlin/OverlayDialogDemo.kt`, `OverlayBottomSheetDemo.kt`, `OverlayListPopupDemo.kt` (and `Window*Demo.kt`).

Contents: [Overlay vs Window](#overlay-vs-window-host) · [back & lifecycle](#back-lifecycle-and-frame-bounds) · [Dialogs & Sheets](#dialogs-and-bottom-sheets) · [ListPopups & Snackbars](#list-popups-and-snackbars)

## Overlay vs Window Host

| Required scope/lifetime | Family | Source & Docs | Integration rule |
|---|---|---|---|
| Scoped to current page & bounds | `Overlay*` | `miuix-ui/.../overlay/`, `overlay*.md` | Requires ancestor `Scaffold` popup host; set `renderInRootScaffold = false` if nested locally (`true` default) |
| Cross-page / standalone window | `Window*` | `miuix-ui/.../window/`, `window*.md` | Standalone platform window/popup layer; no `Scaffold` host required |

**Keep all `Overlay*`, `Window*`, `GlassDialog`, and `GlassBottomSheet` composables composed** while `show` becomes `false` so exit animations and `onDismissFinished` complete.
(`Glass*` overlays are `Scaffold`-hosted, not `Window*` replacements — see [Glass & blur](glass-and-blur.md).)

## Back, Lifecycle, and Frame Bounds

- **System back**: dialog, sheet, and list-popup layouts route back dismissal to `onDismissRequest`. Avoid competing `BackHandler`s unless non-dismissible confirmation requires it.
- **`onDismissFinished`**: fires after exit completes; skipped if reopened mid-flight. Use for delayed cleanup/draft reset, not state transitions.
- **`WindowNavigationEventScope`** (`miuix-ui/.../utils/`): `Window*` popups apply it automatically for predictive back; wrap custom window hosts with it when needed.
- **`LocalWindowComponentFrame` / `WindowComponentFrame`**: constrains `Window*` popups, `Tooltip`, and list popups inside custom client insets and rounded corners.
- **Animation & touch**: layouts apply library `graphicsLayer` before caller `modifier` and release touch blocking before the exit tail completes. Avoid stacking simultaneous page popups.

## Dialogs and Bottom Sheets

Packages: `Overlay*` (`.overlay`), `Window*` (`.window`), `DialogDefaults`/`DialogMotion`/`BottomSheetDefaults`/`SheetMotion` (`.layout`), `LocalDismissState` (`.theme`).
Dialog buttons go inside `content` using `TextButton` + `ButtonDefaults` (no `confirmButton`/`dismissButton` args):

```kotlin
OverlayDialog(
    show = showDialog, // Keep composed while show = false
    title = "Confirm action",
    summary = "Apply changes?",
    onDismissRequest = { showDialog = false },
) {
    Row(horizontalArrangement = Arrangement.spacedBy(20.dp)) {
        TextButton(text = "Cancel", onClick = { showDialog = false }, modifier = Modifier.weight(1f))
        TextButton(
            text = "Confirm",
            onClick = { onConfirm(); showDialog = false },
            colors = ButtonDefaults.textButtonColorsPrimary(),
            modifier = Modifier.weight(1f),
        )
    }
}
```

- **Dialog sizing**: `maxWidth = DialogDefaults.MaxWidth`; `largeScreen: Boolean? = null` auto-detects centered scale/fade vs bottom slide at `840.dp × 480.dp`.
- **Motion presets**: `DialogMotion.Default` / `.Glass` and `SheetMotion.Default` / `.Glass` (`OverlayBottomSheet`, `WindowBottomSheet`, `BottomSheetOverlayLayout`).
- **Sheet header trap**: vertical header space is reserved if **any** of `title`, `startAction`, or `endAction` is non-null (even `title = ""`).
- **Typed `surface` slots (`Overlay*` only)**: `OverlayDialog` and `OverlayBottomSheet` accept `glassDialogSurface` / `glassBottomSheetSurface` (pair with `.Glass` motion). `Window*` lacks `surface` slots.

## List Popups and Snackbars

Demo: `OverlayListPopupDemo.kt` · Wrap anchor and popup together in a `Box`; keep `OverlayListPopup` composed when `show = false`:

```kotlin
Box {
    TextButton(text = "Select", onClick = { showPopup = true })
    OverlayListPopup(
        show = showPopup,
        alignment = PopupPositionProvider.Align.TopStart,
        onDismissRequest = { showPopup = false },
    ) {
        ListPopupColumn {
            items.forEachIndexed { index, label ->
                DropdownImpl(
                    text = label, optionSize = items.size,
                    isSelected = selectedIndex == index, index = index,
                    onSelectedIndexChange = { selectedIndex = it; showPopup = false },
                )
            }
        }
    }
}
```

- **`ListPopupColumn` trap**: measures intrinsic width from **up to the first 8 children only**, clamped `200..288 dp` — check long labels beyond item 8.
- **Safe-area height cap**: `Overlay*`/`Window*` list popups, `GlassPopup`, and `Tooltip` always clamp against `systemBars + displayCutout` (+ `LocalWindowComponentFrame`) intersected with host bounds.
- **Snackbar**: `docs/components/basic/snackbar.md` · Demo: `SnackbarDemo.kt`. Keep host outside covered popups/bars.
