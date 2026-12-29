---
name: miuix-skill-maintainer
description: "Maintainer meta-skill for updating the `miuix-skill` repository when upstream Miuix publishes a new release. 适用场景：适配新版 Miuix、更新 skill、上游发版、maintain/update miuix-skill、维护者同步 `miuix-components` 与 `miuix-xiaomi-style`、准备发版。Not for end-user Android UI development."
---

# Miuix Skill Maintainer

给「维护者 AI」使用的操作手册：在上游 `compose-miuix-ui/miuix` 发布新版本时，基于实际走通的流程更新本仓库两个产品 Skill。普通用户开发应用时不要触发本 Skill。

## 1. 仓库地图

- **两个产品 Skill 定位区别**（不要混写）：
  - `miuix-components/`：**组件路书**——指路到上游 `docs/demo/`、`example/`、`.kt` 源码 + 高频防坑，不复述上游完整 API 文档。
  - `miuix-xiaomi-style/`：**非官方小米风格偏好**——致力让应用贴近小米原生观感；规则大头源于上游 `example`/`docs`，其余标 `(Skill 选择)`，不伪装成上游规定。
- **平台范围**：**Android only**（含平板/折叠屏）；Desktop（`miuix-window`）、iOS、JS、Wasm 已移除。
- **版本与基线声明位置**（`check.yml` 强制校验一致性）：
  - `.codex-plugin/plugin.json`（`version` 与 `description`）
  - `README.md`（版本号 + 40 位 commit SHA）
  - `miuix-components/SKILL.md`（版本号 + tag + 40 位 commit SHA）
  - `miuix-components/references/setup-and-theme.md`（依赖坐标与 SDK/JDK 约束）
  - `miuix-components/references/source-verification.md`（版本与 commit SHA）
- **工具与 CI**：
  - `scripts/check_upstream_update.py`：本地只读对照脚本，输出新旧 tag 差异与失效引用（支持 `--base` 对比任意版本）。
  - `.github/workflows/check.yml`：校验全部 Markdown 链接/锚点、两个产品 `SKILL.md` 的 YAML frontmatter、以及全仓库现行文档（迁移文件除外）中的 Miuix 版本号与 40 位 SHA 一致性。
  - `.github/workflows/release.yml`：按 tag 打包发布 zip 并创建 draft release。

## 2. 上游发版适配流程

### Step A：拉取新 tag 并生成对照清单
1. 在本地上游仓库（默认 `D:\AndroidProjects\miuix-main`）手动 `git fetch --tags` 获取新 release tag（**脚本不联网**）。
2. 在本仓库运行：
   ```powershell
   python scripts/check_upstream_update.py <new-tag> --output update-report.md
   ```
   判据：拿到 10 段清单（`docs/demo` 增删改名、`example/shared` 变更、Skill 中失效引用路径、`docs/components` 增删改名、9 个 `miuix-*` 模块 `.kt` 变更统计、`miuix-icons-symbol` 增删改名与总数、`docs/guide/` 变更、构建/依赖/SDK 变化、公开 API 与默认值 diff 摘要、`miuix-xiaomi-style` 中易腐 `.kt:<line>` 残留）。

### Step B：按清单更新 `miuix-components`（组件路书）
- 更新受影响的 `docs/demo/` 路由、`references/catalog.md`、M3 误用速查表、import 索引、图标名清单与迁移摘要（`references/<version>-migration.md`）。
- **逐条核实**：所有新写法与路径必须对照**新 tag** 取证：
  ```powershell
  git -C D:\AndroidProjects\miuix-main ls-tree -r --name-only <new-tag> docs/demo/ example/shared/
  git -C D:\AndroidProjects\miuix-main show <new-tag>:<path>
  ```
- **不要看 `HEAD` 未发布 API**，**不要凭命名规律猜 demo 路径**；没有独立 demo 的组件显式标注替代指路。

### Step C：复查 `miuix-xiaomi-style`（非官方小米风格偏好）
- 抽出强制规则与具体数值（`dp`、`alpha`、时长、断点等），对照新 tag 的 `example/shared`、`docs/`、`docs/demo`、源码默认值分三类处理：
  1. **a 类（上游实证）**：保留强制口吻，补简短来源文件名与符号名（如 `MainPage.kt` `Card`、`FloatingNavigationBarDefaults.ItemSpacing`），避免易腐硬编码行号。
  2. **b 类（上游无据，Skill 为原生观感所做选择）**：保留规则，标注 `(Skill 选择)`。
  3. **c 类（与上游矛盾）**：修正为上游一致；若认为现写法更贴近小米原生观感，按 b 类保留并**上报作者拍板**。
- 涉及小米原生观感的判断不要臆测，统一列给作者确认。

### Step D：同步版本号与 SHA
逐一更新以下 5 处到新版本与新 tag 对应的 40 位 commit SHA：
- `.codex-plugin/plugin.json`
- `README.md`
- `miuix-components/SKILL.md`
- `miuix-components/references/setup-and-theme.md`
- `miuix-components/references/source-verification.md`
*(同时核查新版本 `-android` 构件的 `compileSdk`、`minSdk` 与 **JVM target** 要求是否变化。)*

### Step E：提交与发布
- **提交拆分**：按文件干净拆分逻辑提交（如 `ci:` / `docs:` / `chore:`），不硬拆 hunk；使用仓库现有 Conventional Commits 简洁祈使句风格（不用「项目名+版本号」前缀）。
- **破坏性变更**：范围收敛或破坏性 API 变化必须在提交正文加 `BREAKING CHANGE:`。
- **发布准备**：准备简洁的中英双语 release notes 草稿，明确旧版本回退 tag/commit；tag 命名沿用上游版本号习惯（如 `v0.9.5-rc06`）。
- **权限红线**：**推送、打 tag、创建 release 必须先经作者批准。**

## 3. 维护红线

- **不脱离上游源码**：未核实的签名、默认值、demo 路径一律不写。
- **守住双 Skill 边界**：`miuix-components` 只指路与防坑，不复述上游文档；`miuix-xiaomi-style` 标清来源，不伪装上游规定。
- **控制体积与可读性**：总字数只减不增（来源标注允许微增）；保持正文长行拆分与入口停读规则不被破坏。
- **Android scope 不回退**：不要把 Desktop（`miuix-window`）/ iOS / JS / Wasm 指导加回来。
- **不擅自对外操作**：未经作者批准，不 `git push`、不打 tag、不建 release、不回复 issue。

## 4. 常见坑

- **上游 `HEAD` 超前于 release tag**：永远以 release tag 为准，不要把未发布改动提前写进 Skill。
- **demo 路径看似规律实则缺失**：例如无独立 `SliderPreferenceDemo.kt`（需指路 `SliderDemo.kt`），必须逐个 `ls-tree` 核实。
- **同名/相似组件 Material 参数误用**：防坑速查表重点盯 `ButtonDefaults`、`TextFieldState`、`Checkbox(ToggleableState)`、`Card(insideMargin)`、`TabRow` vs `GlassTabRow` 参数不对称、`OverlayDropdownMenu` 自管展开态、`MiuixIcons.Symbol` 命名。
- **构件级构建门槛变化**：每次升版必查 `minCompileSdk` / `minSdk` / JVM target（例如 `miuix-nav-android:0.9.5-rc06` 需 JVM 21）。
- **本文件也会被 `check.yml` 扫描**：引用跨目录文件时用行内反引号路径（或确保相对链接与 `#anchor` 真实存在），避免触发断链。
