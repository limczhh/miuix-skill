# Miuix Skills

为 AI 编程助手提供的 **Miuix `0.9.5-rc03`**（Compose Multiplatform / Android / Desktop）开发套件，以插件形式打包两个职责分工明确的 Skill：

| Skill | 帮你解决什么问题 | 入口 |
|---|---|---|
| **miuix-components**（组件路书） | 选组件、查真实 API/包名/模块依赖、修编译错误、核对宿主与降级行为 | [miuix-components/SKILL.md](./miuix-components/SKILL.md) |
| **miuix-guidelines**（页面规范） | 设计页面骨架、导航与 Pager、状态归属、Insets、滚动联动与 UI 审查 | [miuix-guidelines/SKILL.md](./miuix-guidelines/SKILL.md) |

> 本套件面向 Miuix **`0.9.5-rc03`**（固定标签 `v0.9.5-rc03` / 提交 `9620ddbad3d8d23e25eb3bfc314545ba7bad595e`）。旧项目需要升级时，直接让 AI 对照 [RC03 迁移指南](./miuix-components/references/rc03-migration.md) 处理即可。

## 当前版本覆盖亮点（`0.9.5-rc03`）

- **依赖、主题与平台兼容**：`ThemeController`、Scaffold 宿主要求、OriginOS 深色适配与 Android API 24/33 边界 → [依赖与主题](./miuix-components/references/setup-and-theme.md)
- **可变符号图标与视觉效果**：`miuix-icons-symbol`（`MiuixIcons.Symbol.*` / `Symbol` / `rememberSymbolPainter`）、`miuix-blur`、`TiltLight` 与 `Squircle` → [效果与图标](./miuix-components/references/effects-and-icons.md)
- **Glass 组件与模糊降级**：22 个 Glass 组件接入、`GlassBottomSheet`、`Backdrop` 录制与运行时降级 → [Glass 组件](./miuix-components/references/glass-and-blur.md) / [Glass 采用策略](./miuix-guidelines/references/glass-adoption.md)
- **多页导航与页面骨架**：`FloatingNavigationBar`、`HorizontalPager` 与 `miuix-nav` 路由规划 → [应用壳规范](./miuix-guidelines/references/app-shell-and-navigation.md) / [miuix-nav](./miuix-components/references/miuix-nav.md)

## 安装与更新

安装后，AI 工具的 Skill 目录中应直接平铺 `miuix-components/` 和 `miuix-guidelines/`（不要多套一层父目录）：

```text
<skill-root>/
├── miuix-components/SKILL.md
└── miuix-guidelines/SKILL.md
```

### Codex 插件安装（推荐）

```bash
codex plugin marketplace add limczhh/miuix-skill
codex plugin add miuix-skills@miuix-skill
```

更新插件：

```bash
codex plugin marketplace upgrade miuix-skill
```

### 手动复制安装

不支持插件命令时，将仓库中的 `miuix-components/` 和 `miuix-guidelines/` 复制到全局目录（`~/.codex/skills/`、`~/.claude/skills/` 等）或项目目录（`<project>/.codex/skills/`、`<project>/.claude/skills/`）。

<details>
<summary>Windows (PowerShell) 与 macOS / Linux 复制命令</summary>

**PowerShell：**

```powershell
$sourceRoot = "$env:USERPROFILE\.codex\skill-sources"
$repoRoot = "$sourceRoot\miuix-skill"
$skillRoot = "$env:USERPROFILE\.codex\skills"

New-Item -ItemType Directory -Force -Path $sourceRoot | Out-Null
git clone https://github.com/limczhh/miuix-skill.git $repoRoot
New-Item -ItemType Directory -Force -Path "$skillRoot\miuix-components", "$skillRoot\miuix-guidelines" | Out-Null
Copy-Item -Path "$repoRoot\miuix-components\*" -Destination "$skillRoot\miuix-components" -Recurse -Force
Copy-Item -Path "$repoRoot\miuix-guidelines\*" -Destination "$skillRoot\miuix-guidelines" -Recurse -Force
```

**macOS / Linux：**

```bash
mkdir -p ~/.codex/skill-sources ~/.codex/skills
git clone https://github.com/limczhh/miuix-skill.git ~/.codex/skill-sources/miuix-skill
cp -R ~/.codex/skill-sources/miuix-skill/miuix-components ~/.codex/skill-sources/miuix-skill/miuix-guidelines ~/.codex/skills/
```

更新时在源码目录执行 `git pull --ff-only` 后重新复制两个子目录即可。

</details>

## 怎么让 AI 帮你干活

安装后**不需要**自己先记组件名，也**不需要**指定看哪份参考文档。直接用自然语言说明目标界面、平台或问题，AI 会自动选择对应的 Skill 并核对固定版本源码：

- **设计或整理页面**：
  > 我想做一个 Miuix 设置页面，顶部大标题随滚动收起，下面分卡片放开关和选项，帮我搭好骨架。
  >
  > 主页有 3 个 Tab，我想加底部悬浮导航栏，并让列表内容延伸到底栏和状态栏下面。
- **查用法或修报错**：
  > 我想在 TopAppBar 右上角放一个排序图标菜单，用最新的可变符号图标，给出能直接编译的写法和依赖。
  >
  > 帮我检查这个页面接入 Glass 效果后为什么不模糊，怎么保证不支持设备上正常降级。
- **迁移老版本代码**：
  > 这个项目之前用的是旧版 Miuix，帮我升级到 `0.9.5-rc03` 并替换掉过时的图标和弹层用法。

## 仓库结构

```text
miuix-skill/
├── .agents/plugins/marketplace.json    # 插件分发清单
├── .codex-plugin/plugin.json           # Codex 插件元信息
├── miuix-components/                   # 组件 API、模块与版本基线（11 文件）
│   ├── SKILL.md
│   └── references/                     # catalog / setup / controls / bars / overlays / glass / effects / nav / migration / verification
└── miuix-guidelines/                   # 页面规范与设计红线（9 文件）
    ├── SKILL.md
    └── references/                     # workflows / app-shell / layout / glass-adoption / rules/*
```

- 上游仓库：[compose-miuix-ui/miuix](https://github.com/compose-miuix-ui/miuix)（基线：[v0.9.5-rc03 docs](https://github.com/compose-miuix-ui/miuix/tree/9620ddbad3d8d23e25eb3bfc314545ba7bad595e/docs)）
- 当前维护范围：仅 Miuix `0.9.5-rc03`（其他版本不在本仓库维护范围内）
