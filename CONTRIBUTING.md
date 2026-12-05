# Themis 贡献指南

欢迎改进共享规则、接入文档和 Linux 工作负载启动器。开始前，从 [README.md](README.md) 了解仓库结构，再按 [SYSTEM.md](SYSTEM.md) 的条件阅读与你的改动有关的专项规则。

## 先确定改动范围

- 每个 PR 聚焦一个可独立审查的目标。把无关修复、重排和重构留给单独的改动。
- 开 issue 前先查现有讨论。更改授权范围、规则加载方式或 `run-lim` 的兼容性约定时，建议先提出方案，说明受影响的运行时、现有用户和迁移方式。措辞修正、小型缺陷修复和补充测试可以直接提交 PR。
- 修改共享规则时，把约束写在负责该主题的文件里，并从入口按条件引用。共享规则正文用英文，面向使用者的接入说明沿用现有中文。新增需要版本管理的文件时，在 [.gitignore](.gitignore) 加入对应白名单条目。

## 验证改动

- **文档与规则**。审阅完整 diff，运行 `git diff --check`，核对相对链接、标题锚点和按条件加载的文件。涉及接入或加载方式时，按 [README 的接入验证](README.md#3-接入验证) 在受影响的客户端新会话中检查。
- **`run-lim`**。改动启动器时，在 Linux 上运行以下回归测试。若变更会影响真实的资源限制、取消或进程清理，还需在符合 [运行前提](PERFORMANCE.md#launch-a-cpu-only-job) 的环境中通过实际入口验证受影响的行为。

  ```sh
  python3 -B -m unittest discover -s tests -p 'test_run_lim.py'
  ```

## 提交与审查

- 提交标题采用 `type: description`，例如 `docs: clarify runtime setup`。每个提交都须带有经授权的人类签署者的 `Signed-off-by`。Git 配置的提交者就是签署者时，使用 `git commit --signoff`，再核对身份和签署行。详见 [提交要求](GIT.md#commit-message-requirements)。
- PR 说明要解决的问题、实际改动、已执行的验证及其结果。写明尚未验证的行为和原因。有关联的 issue 时，仅在合并即解决该 issue 的情况下用 `Fixes #123`，其余用 `Refs #123`。
- 审阅公开内容时，排除凭据、本机授权记录、私有会话链接和未脱敏日志。发布、审查及合并遵循 [GIT.md](GIT.md) 的授权与门禁要求。
