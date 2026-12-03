# 全局 agent 规范

这些文档保存用户级偏好；文件名不提升指令优先级。保留英文规则正文，便于跨运行时使用；对话默认中文。项目或运行时规则按实际指令层级处理，不在这里另造优先级链。

## 入口与分类

先读 [SYSTEM.md](SYSTEM.md)（已在上下文则复用），再按其中的触发条件选读文件或小节。专项文件被直接点名时也从这里进入。普通 Markdown 指针可用常规文件读取。

| 文件 | 职责 |
| --- | --- |
| [SYSTEM.md](SYSTEM.md) | 沟通、范围与授权、数据保护、证据与汇报、署名、按需加载 |
| [PERFORMANCE.md](PERFORMANCE.md) | 重型任务的资源预算、热保护及退出条件 |
| [AWS.md](AWS.md) | 本项目使用 AWS 新体验时的 Region、服务限制、技能入口与帮助等级 |
| [CODING.md](CODING.md) | 编码、实跑验证、可运行行为变更的代码审查与评分 |
| [Design.md](Design.md) | 前端视觉、交互与聊天后端实施简报 |
| [WORK.md](WORK.md) | 验收、恢复、反馈、等待与阻塞 |
| [CUSTOMER.md](CUSTOMER.md) | 客户项目的画像查找、维护与任务验收 |
| [MODELSPEC.md](MODELSPEC.md) | 阻塞事实查证、验收缺口汇报、主指标选优、交接产物核验 |
| [GIT.md](GIT.md) | Git/GitHub 交付、Signed-off-by、PR 与合并门禁 |
| [TOOLS.md](TOOLS.md) | 浏览器控制、codebase-memory、Graphify、执行环境、RTK、Hindsight |
| [T3CodeAgent.md](T3CodeAgent.md) | T3 Code 顶层实质任务的前台交接、Astra 编排与技术验收、worker 模型选择 |
| [SUBAGENT_INSTRUCTIONS.md](SUBAGENT_INSTRUCTIONS.md) | 模型与参数选择、成本、路由、任务简报、执行校验 |
| [CONTEXTBRIDGE.md](CONTEXTBRIDGE.md) | 委派任务记录、提问与答复 |
| [PRINCIPLES.md](PRINCIPLES.md) | 专项判断原则 |

## 版本管理

本目录由 Git 独立管理。远端、可见性和默认分支以当前检出的实际配置为准，可用 `git remote -v` 和 `git remote show <远端名>` 核对。

版本内容包含共享规范及其目录说明。各宿主的用户级入口通过引用读取本目录。本机授权记录 `AUTHORIZATION.local.md`、凭据、会话记录和本地缓存均应留在本机。`.gitignore` 默认排除未选中的路径，提交前仍需检查实际内容。

后续变更按 [GIT.md](GIT.md) 交付。

## 安装前选择常驻授权

默认不开启任何服务的常驻授权。你可以按服务选择下列权限。开启后，agent 可在当前任务范围内执行所列操作，无需逐项确认，并仍须遵守当前任务限制、运行时审批和服务权限。

| 选择项 | 授权范围 |
| --- | --- |
| `github-v1` | GitHub 完整开发交付，包括提交、推送、创建、更新、审查和合并 PR，以及管理议题、项目、分支、标签、Actions、发布、仓库设置和权限。也包括任务所需的直接推送、强制推送及删除分支、标签和发布。删除仓库始终需要你直接指明要删除的仓库。 |
| `linear-v1` | 管理 Linear，包括创建、编辑、移动、归档、删除、批量整理、状态同步，以及更改共享和权限设置。 |
| `notion-v1` | 管理 Notion，包括创建、编辑、移动、归档、删除、批量整理、状态同步，以及更改共享和权限设置。 |

未选中的服务仍可按当前请求授权操作。例如，请求开 PR 即可执行所需的分支推送。代码实现后的发布、合并和仓库管理须由当前请求涵盖。会丢弃用户本地改动的操作始终需要明确授权。

## 安装与验证

将仓库克隆到你控制且长期可访问的目录。如果选择了常驻授权，由你在该检出根目录创建 `AUTHORIZATION.local.md`，每行写入一个上表中选定的标识。使用仅你可写的普通文件，例如在 Unix 上设置权限为 `600`。确认 `git check-ignore -- AUTHORIZATION.local.md` 输出文件名且 `git ls-files -- AUTHORIZATION.local.md` 无输出。省略该文件即可使用默认设置。取消授权时删除对应行，更新后用新会话核对。

找到当前客户端和 profile 实际加载的用户级入口，按下节示例加入一块引用。把 `<检出根目录>` 替换为实际绝对路径。常见入口如下。

- Codex：`$CODEX_HOME/AGENTS.md`，未设置 `CODEX_HOME` 时通常为 `$HOME/.codex/AGENTS.md`
- Claude Code：通常为 `$HOME/.claude/CLAUDE.md`
- dsh：按已安装版本的文档定位用户级入口
- JetBrains Air、Cindy 等前端：使用各自 profile 实际加载的用户级入口

如果一个 profile 同时读取用户级 `GEMINI.md` 和自己的 `AGENTS.md`，先解析符号链接，确认哪些后端共用这些文件，再选一个有效入口。T3 Code 的角色与模型选择见 [T3CodeAgent.md](T3CodeAgent.md)。

## 推荐接入方式

每个 profile 只加载一次本检出中的共享规则。不同 profile 可以复用同一个用户级入口。

在客户端的用户级入口文件中加入受管块，标记名可自定，示例用 `myworkflow`：

```markdown
<!-- myworkflow:start -->
## Shared global rules

Read `<检出根目录>/SYSTEM.md` in full before task actions unless it is already in context. Follow its conditional reading instructions and the active runtime's instruction hierarchy. Report any required file you cannot read.
<!-- myworkflow:end -->
```

- 若使用原生导入，用其替换示例中的读取指令。Antigravity 使用 `@[Shared global rules](<检出根目录>/SYSTEM.md)`，Gemini CLI 按其版本使用 `@path`。另留一行普通文本 `Shared rules root: <检出根目录>`，使正文内联后仍能定位专项文件和本机授权记录。直接使用示例中的文字指针也可保留路径。
- 受管块让更新可控：同步时只替换 `start` 与 `end` 之间的内容，入口中的其他规则不受影响。
- 专项文件不写进入口。SYSTEM.md 只在触发条件成立时才读 PERFORMANCE、CODING、GIT 等，避免每个会话都付全量上下文成本。
- 入口中原有的工具类规则放在受管块之外，按宿主自身的加载顺序排列，无需重复。

更新与验证：

- 用 `git pull` 更新本仓库，再按受管块同步入口；不要把规则正文复制到入口或业务仓库。
- 首次接入或宿主刷新配置后，从另一个工作目录启动该 profile 的新会话。核对共享正文只加载一次、根目录仍可见，并做一次只读检查，确认能从该根读取专项文件、识别已选的常驻授权。
- 项目级入口保留本项目的条件指针。例如本仓库仅在 AWS 任务中引入 [AWS.md](AWS.md)。

只取少量文件（例如仅用 [GIT.md](GIT.md) 的提交与 PR 规范）也能工作，但会失去条件加载，引用关系需自行维护，因此不作为推荐方式。

## 外部工具推荐

以下工具与本仓库规则配合使用，按需选装；本仓库不依赖其中任何一个。

| 工具 | 用途 |
| --- | --- |
| [RTK](https://github.com/rtk-ai/rtk) | 过滤常见开发命令的输出，减少 agent 读取输出时消耗的 token。 |
| [context-mode](https://github.com/mksglu/context-mode) | 将大量工具输出保留在本地，供 agent 按需检索，节省上下文空间。 |
| [Caveman](https://github.com/JuliusBrussee/caveman) | 缩短 agent 的回复并压缩工具输出，原始输出可恢复。 |
| [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | 在本地持久化代码、文档和基础设施的关系图，支持通过 MCP 查询和按变更选择测试。 |
| [Graphify](https://github.com/Graphify-Labs/graphify) | 将代码、文档、SQL 模式、配置和 PDF 整理成可查询的知识图谱。 |
| [Hindsight](https://github.com/vectorize-io/hindsight) | 让 agent 从过往任务中积累经验，供后续任务复用。 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 为代码审查、调试和测试驱动开发等工程任务提供可复用的 agent 技能。 |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | 引导 agent 用足以解决问题的最小改动完成任务，减少过度设计。 |
