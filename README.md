# Miuix Skills

辅助 AI Agent 开发 **Android 平台 Miuix Compose** 界面的两个 Skill：

| Skill | 帮你解决什么问题 | 入口 |
|---|---|---|
| **miuix-components**（组件路书） | 选组件、查真实 API、配模块依赖、修编译报错，以及处理相关问题 | [miuix-components/SKILL.md](./miuix-components/SKILL.md) |
| **miuix-xiaomi-style**（小米风格偏好） | 规划页面布局、多页导航、滚动联动、小米原生观感偏好与界面检查（非官方） | [miuix-xiaomi-style/SKILL.md](./miuix-xiaomi-style/SKILL.md) |

> 当前仅深度覆盖 **Android**（含平板/折叠屏宽屏适配），面向 Miuix **`0.9.5-rc08`**（tag `v0.9.5-rc08` / commit `14a5fe7c8f897f65f3041bc3348b19a1b7fc89cd`）；Desktop（`miuix-window`）/ iOS / JS / Wasm 不在本 Skill 覆盖范围。`miuix-components` 是**组件路书**（指路到上游 demo/example/源码 + 防坑）；`miuix-xiaomi-style` 是本仓库的**非官方小米风格偏好**（规则大头源于上游 `example`/`docs`，其余为贴近小米原生观感做的 Skill 选择）。旧项目升级对照 [RC08 迁移指南](./miuix-components/references/rc08-migration.md)。

## 写在前面

- [Miuix](https://github.com/compose-miuix-ui/miuix) 是社区开源的 Compose Multiplatform 组件库，提供 **Xiaomi HyperOS 设计风格** 与原生样式体验，**并不是小米官方开源的组件库**。
- `miuix-xiaomi-style` 是尽可能还原小米系统应用风格的**非官方**设计偏好，不是 Miuix 组件库或小米官方规定的写法。如果和你的习惯或要求冲突，直接让 AI 按你的想法修改，不用被它框死。

## 安装与更新

安装后，AI 工具的 Skill 目录中应直接平铺 `miuix-components/` 和 `miuix-xiaomi-style/`（不要多套一层父目录）：

```text
<skill-root>/
├── miuix-components/SKILL.md
└── miuix-xiaomi-style/SKILL.md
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

不支持插件命令时，将仓库中的 `miuix-components/` 和 `miuix-xiaomi-style/` 复制到全局目录（`~/.codex/skills/`、`~/.claude/skills/` 等）或项目目录（`<project>/.codex/skills/`、`<project>/.claude/skills/`）。

<details>
<summary>Windows (PowerShell) 与 macOS / Linux 复制命令</summary>

**PowerShell：**

```powershell
$sourceRoot = "$env:USERPROFILE\.codex\skill-sources"
$repoRoot = "$sourceRoot\miuix-skill"
$skillRoot = "$env:USERPROFILE\.codex\skills"

New-Item -ItemType Directory -Force -Path $sourceRoot | Out-Null
git clone https://github.com/limczhh/miuix-skill.git $repoRoot
New-Item -ItemType Directory -Force -Path "$skillRoot\miuix-components", "$skillRoot\miuix-xiaomi-style" | Out-Null
Copy-Item -Path "$repoRoot\miuix-components\*" -Destination "$skillRoot\miuix-components" -Recurse -Force
Copy-Item -Path "$repoRoot\miuix-xiaomi-style\*" -Destination "$skillRoot\miuix-xiaomi-style" -Recurse -Force
```

**macOS / Linux：**

```bash
mkdir -p ~/.codex/skill-sources ~/.codex/skills
git clone https://github.com/limczhh/miuix-skill.git ~/.codex/skill-sources/miuix-skill
cp -R ~/.codex/skill-sources/miuix-skill/miuix-components ~/.codex/skill-sources/miuix-skill/miuix-xiaomi-style ~/.codex/skills/
```

更新时在源码目录执行 `git pull --ff-only` 后重新复制两个子目录即可。

</details>

## 怎么让 AI 帮你干活

不用自己记组件名，也不用手动指定看哪个文档。直接描述你想做的界面、平台或遇到的问题，AI 会自己挑选对应的 Skill 去查资料和源码：

- **设计或整理页面**：
  > 我想做一个 Miuix 设置页面，顶部大标题随滚动收起，下面分卡片放开关和选项，帮我搭好骨架。
  >
  > 主页有 3 个 Tab，我想加底部悬浮导航栏，并让列表内容延伸到底栏和状态栏下面。
- **查用法或修报错**：
  > 我想在顶部栏右上角加一个排序下拉菜单，帮我把图标和依赖一起配好。
  >
  > 帮我检查这个页面接入 Glass 效果后为什么不模糊，怎么保证不支持的设备上正常降级。
- **迁移老版本代码**：
  > 这个项目之前用的是旧版 Miuix，帮我升级到 `0.9.5-rc08` 并替换掉过时的图标和弹层用法。

---

上游组件库：[compose-miuix-ui/miuix](https://github.com/compose-miuix-ui/miuix)（[当前文档基线](https://github.com/compose-miuix-ui/miuix/tree/14a5fe7c8f897f65f3041bc3348b19a1b7fc89cd/docs)）
