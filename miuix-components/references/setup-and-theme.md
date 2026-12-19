# Setup, Theme, Host, and Color Lookup

Guidebook for Android dependencies, SDK constraints, `MiuixTheme`, `Scaffold`, and semantic color lookup (`0.9.5-rc06`).
Inspect `docs/guide/theme.md`, `docs/guide/colors.md`, and `miuix-ui/.../theme/Colors.kt` for full token values.

Contents: [dependencies & SDK](#dependencies-and-platform-constraints) · [theme & indication](#theme-controller-and-indication) · [typography](#typography-miuixthemetextstyles) · [Scaffold host](#scaffold-host) · [Preview](#android-studio-preview) · [color rules](#color-semantics-and-visual-lookup) · [visual lookup](#visual-to-semantic-lookup) · [color traps](#component-color-traps) · [core roles](#core-color-roles)

## Dependencies and Platform Constraints

Upstream `0.9.5-rc06` versions: Kotlin `2.5.0`, CMP `1.13.0`, kotlinx-serialization `1.13.0`, navigation-event `1.2.0`, AGP `9.5.3`, Gradle `9.9.3`, JDK 21.
Ensure `google()` and `mavenCentral()` are enabled under `dependencyResolutionManagement { repositories { ... } }` in `settings.gradle.kts`.

**Pure Android (`-android` artifacts, recommended default):**

```kotlin
plugins {
    // Required only when using miuix-nav rememberNavBackStack<T>()
    kotlin("plugin.serialization") version "2.5.0" // match your project's Kotlin version
}

android {
    // release(37) { minorApiLevel = 2 } requires AGP 9.x (upstream uses AGP 9.5.3).
    compileSdk {
        version = release(37) {
            minorApiLevel = 2
        }
    }
    defaultConfig { minSdk = 24 }
}

dependencies {
    implementation("top.yukonga.miuix.kmp:miuix-ui-android:0.9.5-rc06")
    implementation("top.yukonga.miuix.kmp:miuix-preference-android:0.9.5-rc06") // optional
    implementation("top.yukonga.miuix.kmp:miuix-icons-symbol-android:0.9.5-rc06") // optional variable Symbols
    implementation("top.yukonga.miuix.kmp:miuix-material-android:0.9.5-rc06") // optional
    implementation("top.yukonga.miuix.kmp:miuix-glass-android:0.9.5-rc06") // optional
    implementation("top.yukonga.miuix.kmp:miuix-nav-android:0.9.5-rc06") // optional
    // miuix-blur-android declares minSdk 33 (also transitive in miuix-glass-android).
}
```

- **Existing KMP projects targeting Android**: use unsuffixed coordinates (e.g. `miuix-ui:0.9.5-rc06`) in `commonMain`. Desktop/iOS/JS/Wasm are out of scope.
- **AAR `compileSdk` trap**: checked AARs declare `minCompileSdk=37`, `minCompileMinorSdk=2`. AGP 8.x lacks the `release(37) { minorApiLevel = 2 }` DSL — upgrade AGP or verify compatibility.
- **`miuix-nav-android` JVM target trap**: set `compileOptions` / Kotlin `jvmTarget` to **21** (Java 17 fails with `INLINE_FROM_HIGHER_PLATFORM`).
- **API 24 vs 33 (`miuix-blur`/`miuix-glass`)**: `minSdk < 33` apps using `miuix-glass` must add `<uses-sdk tools:overrideLibrary="top.yukonga.miuix.kmp.blur" />` in `AndroidManifest.xml` and keep [fallbacks](glass-and-blur.md#blur-controls-and-fallback-matrix).
- **Android helper (`miuix-core`)**: `getRoundedCorner(): Dp` (`@Composable`, API 31+ with dimen fallback) and `platform(): Platform` are exported transitively via `miuix-ui`.

## Theme, Controller, and Indication

Guide: `docs/guide/theme.md` · Source: `miuix-ui/.../theme/MiuixTheme.kt`, `ThemeController.kt`.

- Use one root `MiuixTheme(controller = remember { ThemeController(ColorSchemeMode.System) })`; do not nest per page.
- `ColorSchemeMode`: `System`, `Light`, `Dark`, `MonetSystem`, `MonetLight`, `MonetDark`.
- **Monet trap**: when `keyColor == null`, `ThemeController` delegates to `platformDynamicColors(dark)` without forwarding custom `paletteStyle`/`colorSpec` (`Spec2021`/`Spec2025` only).
- `MiuixTheme` installs `ProvideDisplayCutoutFix`, `MiuixIndication`, and `MiuixOverscrollFactory` (`LocalOverscrollFactory`).
- **OriginOS Dark Mode**: add `<meta-data android:name="android.vivo_nightmode_support" android:value="false" />` inside `<application>` if your app ships both light and dark themes.

## Typography (`MiuixTheme.textStyles`)

Guide: `docs/guide/textstyles.md` · Source: `miuix-ui/.../theme/TextStyles.kt` · Demo: `docs/demo/src/commonMain/kotlin/TextDemo.kt`.

- Read `MiuixTheme.textStyles.<role>` (NOT `MaterialTheme.typography`). Default color is `onBackground`.
- 14 roles: `title1..4`, `headline1..2`, `main`, `paragraph`, `body1..2`, `subtitle`, `button`, `footnote1..2` (customize via `defaultTextStyles(...)`).

## Scaffold Host

Doc: `docs/components/basic/scaffold.md` · Demo: `docs/demo/src/commonMain/kotlin/ScaffoldDemo.kt`.

```kotlin
Scaffold(
    topBar = { TopAppBar(title = "Page") },
    bottomBar = { /* NavigationBar / FloatingNavigationBar */ },
    floatingActionButton = { /* FloatingActionButton */ },
    floatingToolbar = { /* FloatingToolbar */ },
    floatingToolbarPosition = ToolbarPosition.BottomCenter,
) { innerPadding ->
    Column(modifier = Modifier.padding(innerPadding).consumeWindowInsets(innerPadding)) {
        // Apply and consume innerPadding at one primary boundary;
        // for Modifier.verticalScroll, apply padding to the scroll child, not before .verticalScroll().
    }
}
```

Use `Scaffold.floatingToolbar` + `floatingToolbarPosition` so Snackbar spacing stays coordinated.

## Android Studio Preview

No upstream `@Preview` exists. Use deterministic state, explicit Light/Dark `ThemeController` (avoid System/Monet), and a `Scaffold` host for `Overlay*` components.

## Color Semantics and Visual Lookup

Guide: `docs/guide/colors.md` · Demo: `docs/demo/src/commonMain/kotlin/ColorPaletteDemo.kt` · Source: `miuix-ui/.../theme/Colors.kt`.

1. Prefer the component's `*Defaults` factory first (e.g. dropdown selected item uses `tertiaryContainer`, not `primaryContainer`).
2. For custom drawing, read `MiuixTheme.colorScheme.<token>` and pair containers with matching `on*` roles.
3. Do not hardcode light-theme hex values under Monet/dynamic colors.

## Visual-to-Semantic Lookup

Sample hex values are from non-Monet `lightColorScheme()` / `darkColorScheme()`.

| Visual description | Candidate token / API | Default light / dark | Notes |
|---|---|---|---|
| 蓝色主色 / 强调色 | `primary` | `#FF3482FF` / `#FF277AF7` | Accent role; use component primary Defaults |
| 蓝色背景上文字/图标 | `onPrimary` | white / white | Paired foreground for `primary` |
| 强调色容器与前景 | `primaryContainer` / `onPrimaryContainer` | `#FF5D9BFF` / `#FF338FE4` | Not a generic selected-row token |
| 次要按钮灰底 | `secondaryVariant` | `#FFF0F0F0` / `#FF434343` | Default `ButtonDefaults.buttonColors()` container |
| 输入框灰底 | `secondaryContainer` | `#FFF0F0F0` / `#FF434343` | Default `TextFieldDefaults.textFieldColors()` container |
| 下拉选中浅蓝/深色底 | `tertiaryContainer` / `onTertiaryContainer` | `#FFEAF2FF` / `#FF2B3B54` | Dropdown selected item + content |
| 红色错误 / 危险 | `error` / `errorContainer` / `onErrorContainer` | `#FFE94634` / `#FFFDF6F4` | No built-in `warning`, `success`, `alert`, or `info` token |
| 黄色警告/成功/信息 | App semantic token | — | Define explicitly (see example below); do not reuse `error` |
| 页面画布 / 普通表面 | `background` (`onBackground`), `surface` (`onSurface`) | `#FFFFFFFF`/`#FF242424`, `#FFF7F7F7`/black | Generic canvas/surface |
| Card / 分组容器底 | `surfaceContainer` | `#FFFFFFFF` / `#FF242424` | `CardDefaults.defaultColors()` background |
| SearchBar 输入胶囊 | `InputField.color` | `#FFF0F0F0` / `#FF292929` | `surfaceContainerHigh`; `SearchBar` wrapper has no `color` |
| 摘要文字 / 箭头图标 | `onSurfaceVariantSummary` / `onSurfaceVariantActions` | `#99000000` / `#66000000` (light) | Summary vs action affordance |
| 边框 / 分割线 / 遮罩 | `outline` / `dividerLine` / `windowDimming` | `#FFD9D9D9` / `#FFE0E0E0` / `#4D000000` | Structural roles |

## Component Color Traps

Full `*Defaults` definitions live in each component's `.kt` source; watch these non-obvious traps only:
- `ButtonDefaults` owns both `Button` and `TextButton` (`textButtonColors()` / `textButtonColorsPrimary()`; no `TextButtonDefaults`).
- `FloatingActionButton`: container defaults to `primary`, **inner `Surface` content defaults to `onSurface`** — set `Icon(tint = onPrimary)` explicitly.
- `RadioButtonPreferenceDefaults`: selected title/summary default to `primary`, while the inner glyph keeps `RadioButtonColors`.
- `GlassCardDefaults.color()`: translucent fill over blur, auto-switching to opaque `surfaceContainer` inside light/Monet `GlassBottomSheet` fallbacks.
- `ScrollBarDefaults.scrollBarColors()`: `Color.Unspecified` resolves `onSurface` thumb and hides track.

## Core Color Roles

Defined in `miuix-ui/.../theme/Colors.kt` (no built-in `warning`/`info`/`success`/`blue`/`gray`):
- Primary/Secondary/Tertiary/Error groups (`primary*`, `secondary*`, `tertiaryContainer*`, `error*`).
- Surfaces & text (`background`, `surface`, `surfaceVariant`, `surfaceContainer*`, `onSurfaceVariantSummary`, `onSurfaceVariantActions`).
- Structural & slider (`outline`, `dividerLine`, `windowDimming`, `disabledPrimary*`, `disabledSecondary*`, `slider*`).

Minimal app-level semantic color extension (outside Miuix's built-in `Colors`):

```kotlin
val isDark = MiuixTheme.colorScheme.surface.luminance() < 0.5f
val successColor = if (isDark) Color(0xFF4CAF50) else Color(0xFF2E7D32)
val warningColor = if (isDark) Color(0xFFFFB300) else Color(0xFFED6C02)
```
