# `0.9.5-rc07` → `0.9.5-rc08` Migration Summary

Verified delta from `v0.9.5-rc07` (`b461048b56b03983076a7c86d242410c8a1d3553`) to `v0.9.5-rc08` (`14a5fe7c8f897f65f3041bc3348b19a1b7fc89cd`).
Bump Miuix module coordinates to `0.9.5-rc08`.

## Breaking & Signature Changes

- **Major `miuix-icons-symbol` normalization (`179` renamed, `9` deleted, `9` added; total stays `920`)** — [Effects & icons](effects-and-icons.md#icons):
  - **High-frequency renames**: `Close1` → `Close`, `Close3` → `CloseSquare`, `Sort1` → `Sort`, `Sort2` → `SwapVertical`, `Desktop` → `Home`, `HomeScreen` → `HomeFill`, `Error1` → `ErrorBold`, `Error2` → `Error`, `Starred` → `Star`, `Unstar` → `StarFill`, `Waiting` → `Clock`, `WorldClock` → `ClockFill`, `ExpandMore1` → `ExpandMore`, `ExpandMore2` → `UnfoldMore`, `Th1`..`Th31` → `Calendar1`..`Calendar31`, `BatteryNew*Normal`/`Charging` → `Battery*`/`Battery*Charging`.
  - **Deleted (9)**: `BatteryLine`, `Close2`, `ContactsBook`, `IcMultiSplitScreen`, `Recent`, `Reply`, `ScreenshotScreenRecording`, `ToDo`, `UsbDriveBackupRestore`.
  - **Added (9)**: includes `Font`; inspect `miuix-icons-symbol/.../icon/symbol/` or `docs/guide/icons.md` for full renames.

## New APIs & Behavior Fixes

- **`TextFieldPreference` (`miuix-preference`)** — [Controls & menus](controls-and-menus.md#preference-and-menu-demos):
  - New settings row (`TextFieldPreferenceDemo.kt`, `docs/components/extended/textfieldpreference.md`) backed by `TextFieldState` with title on start and end-aligned single-line input (`placeholder`, `readOnly`, `inputTransformation`, `keyboardOptions`, `onKeyboardAction`, `TextFieldPreferenceDefaults.textFieldPreferenceColors()`).
- **Squircle guidance & performance (`miuix-squircle`)** — [Effects & icons](effects-and-icons.md#squircle):
  - Cached default squircle contours, tightened offscreen bounds, and disabled auto-invalidation on modifier nodes.
  - For clipped content redrawing every frame (video/live canvas), prefer `Modifier.clip(rememberSquircleShape(...))` over `squircleClip`/`squircleSurface`.
- **Glass, Overlay & Input fixes**:
  - `GlassDropdownPreference`: prevents expanded state sticking on rapid clicks.
  - `GlassBottomSheet`: default `containerColor` now delegates to `GlassBottomSheetDefaults.containerColor()`.
  - `GlassNavigationBar` / `Badge`: badges stay circular and clamped inside glass nav bars (`Modifier.badgeBounds()`).
  - `Glass` color blending: consolidated and specialized built-in material blend shaders.
  - `Overlay*` & `Dialog`: keeps overlay content updated during opening; hides IME only when closing the focused dialog.
  - `NumberPicker`: emits value changes on drag and fling release.
- **Tooling**: SDK/JDK/Gradle unchanged (`compileSdk` 37 minor 2, `minSdk` 24, JDK 21, Kotlin `2.5.0`, CMP `1.13.0`, AGP `9.5.3`, Gradle `9.9.4`).

## Earlier Releases Jump Summary (`beta03`–`rc06` → `rc07`)

- **`rc06 → rc07`**: `GlassShape.smoothing` → `extension` (`GlassDefaults.Extension = 1.1f`), `GlassCapsule`, `rememberSquircleShape`; removed `ColorPalette(indicatorRadius)`; 580 → 920 symbols (1 deleted, 4 renamed); corner-derived bottom-bar insets; `Checkbox(Boolean)` overload; new `GlassActionBar`; unified `DropdownEntry` on Glass dropdowns; hoistable `GlassSearchOverlay.queryState`; `GlassTopAppBar` alternate buttons & tuned progressive blur (`20.dp`/`18.dp`); `NumberPicker.ItemHeight` `45.dp → 42.dp`; Gradle `9.9.4`.
- **`rc05 → rc06`**: removed `onDraw` from `rememberLayerBackdrop`; `NavigationBarDefaults.ItemHeight` `64.dp → 56.dp`; `MiuixOverscrollEffect(clipToBounds)`; `GlassSearchOverlay` `headerBandFade()`; `GlassDialogButton`/`GlassPopupItem` squircle; `PagerGestureUtils` a11y semantics.
- **`rc04 → rc05`**: static `surfaceContainerHigh` updated; unified `TonalPalette` Monet mapping; removed duplicate `AddWithCircleBottom`; `GlassMotion.headerBandFade()`; opaque `GlassCard` fallback on light/Monet sheets.
- **`rc03 → rc04`**: Kotlin `2.5.0`, CMP `1.13.0`; `KeyboardMouseSharing` & `VerySusceptibleToCold` renames; clipped-backdrop bounds reset; `MiuixIndication(hoverAlpha)` `0.06f → 0.08f`.
- **`rc02 → rc03`**: `miuix-icons-symbol` replaced `miuix-icons` / `miuix-glass-icons` / `MiuixIcons.Basic`; MediaTek resume recreates `LayerBackdrop`; OriginOS `android.vivo_nightmode_support = false`; 4096 px tiling; Gradle `9.9.3`.
- **`rc01 → rc02`**: `GlassBottomSheet(progressiveBlur)` default **`true → false`** (`0.dp` `innerPadding` when `false`); `rememberListPopupLayoutInfo` made `internal`; `BandOverhang` `32.dp → 10.dp`; new `GlassScrollableTabRow`; `ScrollBar(interactive = true)`.
- **`beta03 → rc01`**: `GlassBottomSheet.content` takes `(PaddingValues) -> Unit`; `miuix-preference` `onDismissFinished` moved last; new `GlassCard`, `DialogMotion`/`SheetMotion`, and `miuix-nav` `NavTransitions.Expansion`.
