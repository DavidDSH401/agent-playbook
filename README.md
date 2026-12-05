# Themis

Themis 是一套可跨运行时使用的全局 agent 提示词，涵盖工作方式、验证与授权。共享规则正文使用英文，按实际指令层级加载。模型和推理强度按任务与当前运行时能力选择，最高为 `high` 或其文档定义的等效档位。[模型与委派规则](SYSTEM.md#model-use-and-delegation)

## 入口与分类

先读 [SYSTEM.md](SYSTEM.md)（已在上下文则复用），再按其中的触发条件选读专项文件或小节。专项文件被直接点名时也从这里进入。普通 Markdown 指针可用常规文件读取。

| 文件 | 触发方式 | 职责 |
| --- | --- | --- |
| [SYSTEM.md](SYSTEM.md) | 用户级入口直接加载 | 沟通、范围与授权、数据保护、证据与汇报、署名、按需加载 |
| [PERFORMANCE.md](PERFORMANCE.md) | `SYSTEM.md` 按条件加载 | 重型任务的资源预算、热保护及退出条件 |
| [CODING.md](CODING.md) | `SYSTEM.md` 按条件加载 | 编码、实跑验证、可运行行为变更的代码审查与评分 |
| [Design.md](Design.md) | `SYSTEM.md` 按条件加载 | 前端视觉、企业数据界面、聊天交互与聊天后端实施简报 |
| [WORK.md](WORK.md) | `SYSTEM.md` 按条件加载 | 复杂与持续任务的验收、恢复、反馈、等待与阻塞 |
| [CUSTOMER.md](CUSTOMER.md) | `SYSTEM.md` 按条件加载 | 客户项目的画像查找、维护与任务验收 |
| [MODELSPEC.md](MODELSPEC.md) | `SYSTEM.md` 按条件加载 | 阻塞事实查证、验收缺口汇报、主指标选优、交接产物核验 |
| [GIT.md](GIT.md) | `SYSTEM.md` 按条件加载 | Git/GitHub 交付、Signed-off-by、PR 与合并门禁 |
| [TOOLS.md](TOOLS.md) | `SYSTEM.md` 按条件加载 | 浏览器控制、codebase-memory、Graphify、执行环境、RTK、Hindsight |
| [T3CodeAgent.md](T3CodeAgent.md) | `SYSTEM.md` 按条件加载 | T3 Code 委派接口、任务交接与验收职责 |
| [SUBAGENT_INSTRUCTIONS.md](SUBAGENT_INSTRUCTIONS.md) | `SYSTEM.md` 按条件加载 | 子 agent 模型与参数选择、成本、路由、任务简报、执行校验 |
| [PRINCIPLES.md](PRINCIPLES.md) | `SYSTEM.md` 按条件加载 | 专项判断原则 |
| [CONTEXTBRIDGE.md](CONTEXTBRIDGE.md) | [SUBAGENT_INSTRUCTIONS.md](SUBAGENT_INSTRUCTIONS.md) 按需引入 | 多位参与者共享任务决策、提问与答复 |
| [AWS.md](AWS.md) | 本仓库 [AGENTS.md](AGENTS.md) 在 AWS 任务中引入 | AWS 技能检索入口，以及适用于 AWS 新体验的 Region、服务限制与帮助等级 |

仓库内其余受跟踪文件：

- **仓库级协作与项目说明**：[AGENTS.md](AGENTS.md) 及 `docs/agents/`（[domain.md](docs/agents/domain.md)、[issue-tracker.md](docs/agents/issue-tracker.md)、[triage-labels.md](docs/agents/triage-labels.md)）。
- **贡献指南**：[CONTRIBUTING.md](CONTRIBUTING.md) 说明变更范围、验证、提交签署和 PR 审查要求。
- **受控重型任务启动器与回归测试**：[scripts/run-lim](scripts/run-lim) 与 [tests/test_run_lim.py](tests/test_run_lim.py)。启动器仅支持 Linux，沿用 `myworkflow-heavy.scope` 和 `/var/tmp/myworkflow-heavy`，供升级前后的版本共享任务锁和热冷却状态。运行前提与资源约束见 [PERFORMANCE.md](PERFORMANCE.md#launch-a-cpu-only-job)。

## 快速接入

每个 profile 只加载一次本检出中的共享规则；不同 profile 可以复用同一个用户级入口。

### 1. 克隆仓库

Themis 默认克隆到用户主目录下的 `.themis`。也可将命令的目标路径改为其他由你控制且长期可访问的目录。

**Linux / macOS**

```sh
git clone https://github.com/DavidHLP/Themis.git "$HOME/.themis"
```

**Windows PowerShell**

```powershell
git clone https://github.com/DavidHLP/Themis.git (Join-Path $HOME '.themis')
```

**Windows CMD**

```bat
git clone https://github.com/DavidHLP/Themis.git "%USERPROFILE%\.themis"
```

### 2. 配置客户端用户级入口

找到当前客户端与实际 profile 加载的用户级入口。以下示例使用默认路径 `~/.themis`。如果检出位置不同，或者所选入口不支持 `~` 展开（包括原生导入），请将示例中的 `~/.themis` 换为实际检出目录的绝对路径（常见形式为 Linux `/home/<user>/.themis`、macOS `/Users/<user>/.themis`、Windows `C:/Users/<user>/.themis`，或按客户端要求使用反斜杠路径）。下列入口的位置以客户端版本和 profile 配置为准。

- Codex：`$CODEX_HOME/AGENTS.md`（未设置 `CODEX_HOME` 时通常为 `~/.codex/AGENTS.md`，Windows 对应 `%USERPROFILE%\.codex\AGENTS.md`）
- Claude Code：通常为 `~/.claude/CLAUDE.md`（Windows 对应 `%USERPROFILE%\.claude\CLAUDE.md`）
- Antigravity / Gemini CLI：按当前版本与 profile 实际加载的用户级规则或 `GEMINI.md` 入口定位
- dsh：按已安装版本的文档定位用户级入口
- T3 Code：按其启用的底层 provider 对应的用户级入口配置，委派时参考 [T3CodeAgent.md](T3CodeAgent.md)
- JetBrains Air、Cindy 等前端：使用各自 profile 实际加载的用户级入口

如果一个 profile 同时读取用户级 `GEMINI.md` 和自己的 `AGENTS.md`，先解析符号链接，确认哪些后端共用这些文件，再只选一个有效入口写入。

在选定的用户级入口中加入受管块（标记名可自定，示例用 `themis`）：

```markdown
<!-- themis:start -->
## Shared global rules

Read `~/.themis/SYSTEM.md` in full before task actions unless it is already in context. Follow its conditional reading instructions and the active runtime's instruction hierarchy. Report any required file you cannot read.
<!-- themis:end -->
```

接入要点：

- **原生导入**：若客户端支持原生导入，可用其替换示例中的读取指令（例如 Antigravity 使用 `@[Shared global rules](~/.themis/SYSTEM.md)`，Gemini CLI 按其版本使用 `@path`；不展开 `~` 时写绝对路径），并另留一行普通文本 `Shared rules root: ~/.themis`（或对应绝对路径），使正文内联后仍能定位专项文件和本机授权记录。直接使用示例中的文字指针也可保留路径。
- **不把专项文件写进入口**：[SYSTEM.md](SYSTEM.md) 只在触发条件成立时才读 `PERFORMANCE.md`、`CODING.md`、`GIT.md` 等，避免每个会话都承担全量上下文成本。
- **不覆盖既有规则**：受管块用于在模板或路径变化时只替换 `start` 与 `end` 之间的内容；入口中原有的工具类规则放在受管块之外，按宿主自身加载顺序排列。
- **个人偏好**：把默认语言和本机工作习惯写在客户端用户级入口的受管块之外。客户端启动默认值与可用的硬性推理限制由宿主配置，按 [模型与委派规则](SYSTEM.md#model-use-and-delegation) 设置。
- **保留项目级条件指针**：业务仓库或本仓库的项目级入口只放项目自身规则，例如本仓库仅在 AWS 任务中引入 [AWS.md](AWS.md)。
- **不建议拆分单文件复用**：专项规则通常依赖 [SYSTEM.md](SYSTEM.md)（例如 [GIT.md](GIT.md) 要求先加载 `SYSTEM.md` 并受其授权与范围规则约束）。仅截取部分文件时需一并保留其依赖并自行维护引用关系。

### 3. 可选：启用常驻授权

默认不开启任何服务的常驻授权。未启用时，agent 仍可在当前明确请求覆盖的范围内操作（例如请求开 PR 即可推送对应分支；仅请求实现代码则不含发布、合并或仓库管理）。

如需按服务启用常驻授权，开启后 agent 可在当前任务范围内执行对应操作而无需逐项确认，但仍须遵守当前任务限制、运行时审批与服务权限。启用前请核对高影响边界与 [SYSTEM.md](SYSTEM.md#scope-and-authorization) 中的完整权威定义：

| 选择项 | 关键影响摘要（完整范围以 [SYSTEM.md](SYSTEM.md#scope-and-authorization) 为准） |
| --- | --- |
| `github-v1` | 覆盖任务范围内的提交、推送、PR 审查与合并、分支/标签/发布/Actions/仓库设置与权限管理，含任务所需的直接推送、强制推送与删除分支/标签/发布。**删除仓库**与**丢弃用户本地改动**始终需要单独明确授权。 |
| `linear-v1` | 覆盖 Linear 的创建、编辑、移动、归档、删除、批量整理、状态同步及共享与权限设置。 |
| `notion-v1` | 覆盖 Notion 的创建、编辑、移动、归档、删除、批量整理、状态同步及共享与权限设置。 |

开启或调整步骤：

1. 在**有效用户级入口所指向的 `SYSTEM.md` 同目录**创建 `AUTHORIZATION.local.md`，每行写一个选中的标识（如 `github-v1`）；省略该文件即保持全部关闭。
2. 该文件必须位于你控制的检出目录，且为**当前用户所有、非符号链接（含 Windows 联接点）的普通文件、对其他用户不可写**（Linux / macOS 上可设为 `chmod 600`，Windows 上可在文件「属性 → 安全」或通过 `icacls` 核对和限制写权限）。多检出并存时，仅生效于用户级入口选中的那份 `SYSTEM.md` 同目录（或你显式指定的可信来源）。项目级指针不能授予常驻授权。
3. 核验未被 Git 追踪：`git check-ignore -- AUTHORIZATION.local.md` 应输出文件名，且 `git ls-files -- AUTHORIZATION.local.md` 无输出。
4. 取消授权时删除对应行或删除该文件，并在新会话中复核。

### 4. 接入验证

首次接入、修改入口或宿主刷新配置后，从**另一个工作目录**启动该 profile 的新会话，执行只读检查：

1. **核对单次加载**：若宿主展示了已加载的规则/上下文来源，先据此确认共享规则正文只加载了一次（模型自报不能单独证明加载次数）。
2. **只读自检**：向新会话发起一次只读提问，要求其报告：当前生效的共享规则根目录路径、能否从该目录读取一个专项文件（如 `GIT.md`）、以及识别到的常驻授权状态是否与你本地选择一致。

## 更新与迁移

- **常规更新**：在 `~/.themis`（或你自定义的检出目录）执行 `git pull` 即可更新被引用规则。只要检出路径、导入方式和受管块模板未变，**无需修改客户端入口**；不要把规则正文复制到入口或业务仓库。
- **需要同步入口的情况**：仅当更换检出目录、切换文字指针/原生导入方式、或更新受管块模板时，手动替换各客户端入口中 `<!-- themis:start -->` 与 `<!-- themis:end -->` 之间的内容（历史入口若使用旧标记名如 `myworkflow`，可按原标记替换或一并切换为 `themis`）。
- **从旧版入口迁移**（旧入口曾直接复制规则正文、存在多处重复导入，或准备迁移检出目录）：
  1. 先备份待修改的用户级入口文件，并核对当前 profile 实际读取的所有入口及符号链接，避免同时从多处加载。
  2. 移除入口中复制的规则正文与重复引用，改为单一受管块指针或原生导入。原生导入时保留 `Shared rules root:` 路径行，指向实际检出目录。
  3. 若更换了检出目录，将 `AUTHORIZATION.local.md` 迁移到新 `SYSTEM.md` 同目录并重新确认文件归属、非符号链接、权限及 `git check-ignore` / `git ls-files` 结果；清理或停用旧路径的入口指向，避免授权与规则错配。
  4. 按「接入验证」在另一个工作目录开启新会话确认生效；若出现规则缺失或重复加载，先恢复备份入口再排查实际加载链。

## 版本管理

本目录由 Git 独立管理。远端、可见性和默认分支以当前检出的实际配置为准，可用 `git remote -v` 和 `git remote show <远端名>` 核对。

- [.gitignore](.gitignore) 采用**默认全屏蔽、白名单放行（inverse selection）**策略：仅明确列出的受跟踪路径会进入 Git，本机授权记录 `AUTHORIZATION.local.md`、凭据、会话记录与本地缓存默认均被排除。新增需纳入版本管理的文件时，须显式加入 `.gitignore` 白名单；提交前仍需检查实际改动内容。
- 后续变更按 [GIT.md](GIT.md) 交付。

## 外部工具推荐

以下工具均为按需选装，本仓库不依赖其中任何一个。标有 [TOOLS.md](TOOLS.md) 链接的工具在本仓库中有配套使用规范，其余仅作互补参考。

| 工具 | 用途 |
| --- | --- |
| [RTK](https://github.com/rtk-ai/rtk) | 过滤常见开发命令的输出，减少 agent 读取输出时消耗的 token（配套规范见 [TOOLS.md](TOOLS.md#rtk)）。 |
| [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | 在本地持久化代码、文档和基础设施的关系图，支持通过 MCP 查询和按变更选择测试（配套规范见 [TOOLS.md](TOOLS.md#structural-code-exploration-and-graphify)）。 |
| [Graphify](https://github.com/Graphify-Labs/graphify) | 将代码、文档、SQL 模式、配置和 PDF 整理成可查询的知识图谱（配套规范见 [TOOLS.md](TOOLS.md#structural-code-exploration-and-graphify)）。 |
| [Hindsight](https://github.com/vectorize-io/hindsight) | 让 agent 从过往任务中积累经验，供后续任务复用（配套规范见 [TOOLS.md](TOOLS.md#shared-hindsight-standard)）。 |
| [context-mode](https://github.com/mksglu/context-mode) | 将大量工具输出保留在本地，供 agent 按需检索，节省上下文空间。 |
| [Caveman](https://github.com/JuliusBrussee/caveman) | 缩短 agent 的回复并压缩工具输出，原始输出可恢复。 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 为代码审查、调试和测试驱动开发等工程任务提供可复用的 agent 技能。 |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | 引导 agent 用足以解决问题的最小改动完成任务，减少过度设计。 |
| [T3 Code](https://github.com/pingdotgg/t3code) | 从任意电脑或手机远程访问和控制 Codex、Claude Code 等编码 agent。 |
