<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/banner-light.svg">
  <img alt="Themis — Global Agent Rulebook" src="docs/assets/banner-light.svg" width="100%">
</picture>

<h1>Themis</h1>

<p>English · <a href="README.zh-CN.md" lang="zh-CN">简体中文</a></p>

<p>One set of global instructions for coding agents across runtimes, with shared rules for verification, authorization, and delivery.</p>

<p>
  <a href="#quick-start">Quick start</a> ·
  <a href="#standing-authorization">Standing authorization</a> ·
  <a href="#rule-map">Rule map</a> ·
  <a href="#updates-and-migration">Updates and migration</a> ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

</div>

<a name="为什么用-themis"></a>

## How Themis works

Point each agent profile at [SYSTEM.md](SYSTEM.md) in the same local checkout. It loads once per session and tells the agent when to read specialized guidance. Keep personal preferences in the client’s user-level configuration and project rules in the project itself. Updating the checkout updates the shared rules for every profile that points to it.

Themis follows the host’s instruction hierarchy and permission model. Choose the lowest reasoning effort that meets the task, up to `high` or its documented equivalent. The host manages startup defaults and any enforced limits. [Model use and delegation](SYSTEM.md#model-use-and-delegation)

<a name="快速接入"></a>

## Quick start

<a name="1-克隆仓库"></a>

### 1. Clone the repository

The default checkout is `~/.themis`. On Linux and macOS, set `THEMIS_ROOT` to a different absolute path before cloning if needed. Quote paths that contain spaces.

```sh
(
  clone_dir="${THEMIS_ROOT:-$HOME/.themis}"
  case "$clone_dir" in
    /*) git clone https://github.com/DavidHLP/Themis.git "$clone_dir" ;;
    *) printf '%s\n' 'THEMIS_ROOT must be an absolute path.' >&2; exit 1 ;;
  esac
)
```

<details>
<summary>Windows clone commands</summary>

**PowerShell**

```powershell
git clone https://github.com/DavidHLP/Themis.git (Join-Path $HOME '.themis')
```

**Command Prompt**

```bat
git clone https://github.com/DavidHLP/Themis.git "%USERPROFILE%\.themis"
```

To use a custom location, replace the destination with a quoted absolute path.

</details>

<a name="2-配置客户端用户级入口"></a>

### 2. Configure the user-level entry file

Use the file actually loaded by your client version and profile.

| Client | Typical user-level entry |
| --- | --- |
| Codex | `$CODEX_HOME/AGENTS.md` or, by default, `~/.codex/AGENTS.md` on Linux and macOS and `%USERPROFILE%\.codex\AGENTS.md` on Windows. |
| Claude Code | Typically `~/.claude/CLAUDE.md` on Linux and macOS and `%USERPROFILE%\.claude\CLAUDE.md` on Windows. |
| Antigravity and Gemini CLI | The user-level rule file or `GEMINI.md` loaded by the active profile. |
| T3 Code | The user-level entry for the underlying provider. See [T3CodeAgent.md](T3CodeAgent.md) for delegation. |
| dsh, JetBrains Air, Cindy, and other clients | The user-level entry documented for the installed version and active profile. |

Add this block to one effective entry per profile. If a profile reads both `GEMINI.md` and `AGENTS.md`, resolve symlinks and check which profiles share those files before choosing the entry. Replace `~/.themis` with the actual absolute checkout path if it differs or the client cannot expand `~`.

```markdown
<!-- themis:start -->
## Shared global rules

Read `~/.themis/SYSTEM.md` in full before task actions unless it is already in context. Follow its conditional reading instructions and the active runtime's instruction hierarchy. Report any required file you cannot read.
<!-- themis:end -->
```

Keep existing rules and personal preferences outside the managed block. Let `SYSTEM.md` load specialized files as needed. Those files rely on its shared rules and scope, so keep the checkout together.

If your client supports native imports, you can replace the reading instruction with its import syntax. For example, Antigravity supports `@[Shared global rules](~/.themis/SYSTEM.md)`, and Gemini CLI uses `@path` where supported. Keep a separate plain-text line such as `Shared rules root: ~/.themis` in the block so the agent can find neighboring files after the host inlines `SYSTEM.md`.

<a name="3-接入验证"></a>
<a name="4-接入验证"></a>

### 3. Verify the setup

Open a new session with the configured profile from a different working directory. If the host shows loaded instruction sources, confirm there that the shared rules were loaded once. Then ask the agent to do this read-only check and compare the answer with your local configuration.

```text
Report the active shared rules root, whether you can read GIT.md from it,
and which standing authorizations you recognize. Do not change any files.
```

<a name="可选启用常驻授权"></a>
<a name="3-可选启用常驻授权"></a>

## Standing authorization

Standing authorization is off by default. An explicit request can still authorize individual actions, such as pushing a branch to open a pull request. A standing grant lets the agent perform covered operations within the current task, subject to host approvals and service permissions. [Scope and authorization](SYSTEM.md#scope-and-authorization)

| Identifier | Scope |
| --- | --- |
| `github-v1` | GitHub development delivery, including commits, pushes, PR reviews and merges, issues, projects, Actions, branch, tag, and release management, and repository settings and permissions. Includes in-scope direct pushes, force pushes, and deletion of branches, tags, and releases. |
| `linear-v1` | Linear management, including creation, edits, moves, archival, deletion, bulk organization, status synchronization, sharing, and permissions. |
| `notion-v1` | Notion management, including creation, edits, moves, archival, deletion, bulk organization, status synchronization, sharing, and permissions. |

> [!CAUTION]
> Deleting a repository requires an explicit instruction naming it. Discarding local user changes also requires explicit authorization. Project-level instructions cannot grant standing authorization.

1. Set `THEMIS_ROOT` to the absolute directory of the trusted `SYSTEM.md` selected by your user-level entry, even if you used the default location. For that default, use `export THEMIS_ROOT="$HOME/.themis"` in Linux or macOS, `$env:THEMIS_ROOT = Join-Path $HOME '.themis'` in PowerShell, or `set "THEMIS_ROOT=%USERPROFILE%\.themis"` in Command Prompt.
2. Create `AUTHORIZATION.local.md` beside that `SYSTEM.md`, with one selected identifier per line. Use a checkout you control and a regular file you own. The file must be free of symlinks and Windows reparse points, writable only by you, ignored by Git, and absent from the index.
3. On Linux and macOS, use the check below before relying on the grant. It restricts file permissions and removes any ACL on macOS. On Windows, verify ownership and restrict write access through file security settings or `icacls`, then check ignore and index status in the actual checkout.

   ```sh
   (
     unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE \
       GIT_LITERAL_PATHSPECS GIT_GLOB_PATHSPECS GIT_NOGLOB_PATHSPECS GIT_ICASE_PATHSPECS || exit 1
     case "${THEMIS_ROOT:-}" in
       /*) cd "$THEMIS_ROOT" || exit 1 ;;
       *) printf '%s\n' 'Set THEMIS_ROOT to the absolute checkout path.' >&2; exit 1 ;;
     esac
     git_prefix=$(git rev-parse --show-prefix) || exit 1
     if [ -n "$git_prefix" ] || [ -L SYSTEM.md ] || [ ! -f SYSTEM.md ]; then
       printf '%s\n' 'Choose a checkout root containing SYSTEM.md as a regular file.' >&2
       exit 1
     fi

     authorization=AUTHORIZATION.local.md
     if [ -L "$authorization" ] || [ ! -f "$authorization" ] || [ ! -O "$authorization" ]; then
       printf '%s\n' 'Use an authorization file you own that is a regular file and not a symlink.' >&2
       exit 1
     fi
     if ! git check-ignore --quiet --no-index -- "$authorization"; then
       printf '%s\n' 'Git must ignore the authorization file.' >&2
       exit 1
     fi
     indexed=$(git ls-files -- ":(icase)$authorization") || exit 1
     if [ -n "$indexed" ]; then
       printf '%s\n' 'The authorization file must be absent from the Git index.' >&2
       exit 1
     fi

     platform=$(uname -s) || exit 1
     case "$platform" in
       Darwin|Linux) ;;
       *) printf '%s\n' 'This check supports Linux and macOS.' >&2; exit 1 ;;
     esac
     chmod 600 "$authorization" || exit 1
     if [ "$platform" = Darwin ]; then
       chmod -N "$authorization" || exit 1
     fi
     printf '%s\n' 'Authorization file checks passed.'
   )
   ```

4. To revoke a grant, remove its line or delete the file, then verify the result in a new session.

<a name="加载架构"></a>

## Loading order

```mermaid
flowchart TB
    Entry["User-level entry<br/>AGENTS.md · CLAUDE.md · GEMINI.md"]
    Core["SYSTEM.md<br/>Loaded once per session"]
    Auth["AUTHORIZATION.local.md<br/>Optional · local · ignored by Git"]
    Rules["Specialized guidance<br/>Read when the task calls for it"]

    Entry -->|"Managed block or native import"| Core
    Core -->|"Conditional reading"| Rules
    Core -.->|"Verified beside the trusted SYSTEM.md"| Auth
```

Project-level instructions apply to the current repository. For example, this repository’s [AGENTS.md](AGENTS.md) points to [AWS.md](AWS.md) for AWS tasks.

<a name="规则地图"></a>

## Rule map

| File | When to read it |
| --- | --- |
| [SYSTEM.md](SYSTEM.md) | At session start, for scope, authorization, verification, and conditional reading rules. |
| [CODING.md](CODING.md) | For code edits or runnable changes. For documentation edits, read its verification section. |
| [GIT.md](GIT.md) | Before repository edits or Git and GitHub writes. |
| [PERFORMANCE.md](PERFORMANCE.md) | Before starting heavy work, for resource budgets and thermal safeguards. |
| [Design.md](Design.md) | For UI design, implementation, and review, including chat-specific work. |
| [WORK.md](WORK.md) | For complex, multi-stage, resumed, or ongoing work. |
| [SUBAGENT_INSTRUCTIONS.md](SUBAGENT_INSTRUCTIONS.md) | Before preparing an authorized delegation. |
| [T3CodeAgent.md](T3CodeAgent.md) | Before using T3 Code delegation routes. |
| [CONTEXTBRIDGE.md](CONTEXTBRIDGE.md) | When referenced by the subagent instructions for shared task decisions and questions. |
| [PRINCIPLES.md](PRINCIPLES.md) | For the specific judgment calls identified in `SYSTEM.md`. |
| [MODELSPEC.md](MODELSPEC.md) | For the relevant guidance on blockers, acceptance gaps, quantitative trials, or handoffs. |
| [CUSTOMER.md](CUSTOMER.md) | When task intake reveals a customer-project signal. |
| [TOOLS.md](TOOLS.md) | For the relevant browser, code exploration, execution, RTK, or Hindsight section. |
| [AWS.md](AWS.md) | For AWS work in this repository, as directed by `AGENTS.md`. |

The repository also includes a Linux-only [workload launcher](scripts/run-lim) and its [regression tests](tests/test_run_lim.py). The launcher retains `myworkflow-heavy.scope` and `/var/tmp/myworkflow-heavy` so pre-upgrade and current versions share the job lock and cooldown state. [Launcher prerequisites](PERFORMANCE.md#launch-a-cpu-only-job)

<a name="更新与迁移"></a>

## Updates and migration

Update the checkout with `git pull --ff-only`. A diverged branch stops the update and preserves the existing history. The user-level entry needs an edit only when you change the checkout path, import style, or managed-block template.

On Linux and macOS, set `THEMIS_ROOT` to your actual absolute checkout path, then run the command below. On Windows, run `git pull --ff-only` from the root of the actual Themis checkout.

```sh
(
  unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_INDEX_FILE || exit 1
  case "${THEMIS_ROOT:-}" in
    /*) cd "$THEMIS_ROOT" || exit 1 ;;
    *) printf '%s\n' 'Set THEMIS_ROOT to the absolute checkout path.' >&2; exit 1 ;;
  esac
  git_prefix=$(git rev-parse --show-prefix) || exit 1
  if [ -n "$git_prefix" ] || [ ! -f SYSTEM.md ]; then
    printf '%s\n' 'Choose the Themis checkout root containing SYSTEM.md.' >&2
    exit 1
  fi
  git pull --ff-only
)
```

<details>
<summary>Migrate copied rules, duplicate imports, or an old checkout</summary>

1. Back up the user-level entry files that you will edit. Identify every file and symlink the profile loads.
2. Replace copied rules and duplicate imports with one managed block per profile. Keep the root path visible with native imports. For an older block marked `myworkflow`, you can keep its markers or switch them to `themis`.
3. If you moved the checkout and use standing authorization, move the local authorization file beside the new `SYSTEM.md`. Update `THEMIS_ROOT`, repeat the [authorization checks](#standing-authorization), and remove stale pointers.
4. [Verify the setup](#3-verify-the-setup) in a fresh session from a different working directory. Restore the backed-up entry files if a load check fails, then trace which file the profile is reading.

</details>

<a name="版本管理"></a>

## Version control

Use `git remote -v` and `git remote show <remote>` to confirm the repository and default branch for your checkout. The [Git allowlist](.gitignore) excludes new paths by default, including local authorization, credentials, session data, and caches. Add new public files to the allowlist and review the staged diff before committing. [Git and GitHub delivery](GIT.md)

<a name="外部工具推荐"></a>

## Optional tools

| Tool | What it adds |
| --- | --- |
| [RTK](https://github.com/rtk-ai/rtk) | Filters development command output to reduce context use. [Themis guidance](TOOLS.md#rtk) |
| [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) and [Graphify](https://github.com/Graphify-Labs/graphify) | Queryable graphs for exploring code and related files. [Themis guidance](TOOLS.md#structural-code-exploration-and-graphify) |
| [Hindsight](https://github.com/vectorize-io/hindsight) | Memory from prior tasks that agents can retrieve in later sessions. [Themis guidance](TOOLS.md#shared-hindsight-standard) |
| [T3 Code](https://github.com/pingdotgg/t3code) | Remote access to coding agents from a computer or phone. |
| [context-mode](https://github.com/mksglu/context-mode) | Keeps large tool outputs available for retrieval on demand. |
| [Caveman](https://github.com/JuliusBrussee/caveman) | Concise agent responses and compressed tool output. |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Reusable skills for code review, debugging, and test-driven development. |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Guidance for keeping changes as small as the task allows. |

<a name="参与贡献"></a>

## Contributing

Contributions to the shared rules, setup documentation, and Linux workload launcher are welcome. Keep the diff focused, check the affected links and behavior, and include the human signer’s `Signed-off-by` trailer. [Contribution guide](CONTRIBUTING.md) · [Commit message requirements](GIT.md#commit-message-requirements)
