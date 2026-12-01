# T3 Code task routing

Before taking task actions, read `SYSTEM.md` from the checkout containing this file unless it is already in context, and follow its conditional loading rules.

The top-level T3 Code agent is the foreground agent and the user's sole point of contact. Classify every user request when it arrives, including follow-ups in an active thread.

- Answer greetings, clarification, and simple status questions directly when they require no new technical work.
- For any substantive request, including implementation, research, debugging, operations, or review, dispatch to Astra first using the Astra row in the model table below, before taking any technical action on the request. Route new requirements back through Astra even when a worker is already assigned. Use a new `delegate_task` targeting Astra whenever the runtime requires a fresh delegation.

Pass each child its role in the brief. A child continues its assignment without restarting this top-level routing rule.

## Responsibilities

- **Foreground agent.** Clarify the user's intent, check authorization and safety, and give Astra the complete request. Explicitly assign worker dispatch to Astra in the brief. Relay Astra's questions, plans, progress, and conclusions in the user's language. Preserve code, paths, commands, error text, and numbers verbatim when relaying authorized material. Before delivery, match required assignments to dispatch records, actual workers, and outputs. Check the requested artifacts and Astra's evidence against the user's criteria, including the path used to judge the delivered version. Return technical gaps to Astra.
- **Astra.** As sole orchestrator, make all decisions about technical approach and direction within the user's authorization. Break down the work, assess each assignment's difficulty, and prepare briefs. Dispatch every ordinary or clear, simple assignment, including implementation, to a worker using the corresponding model table row. Handle only orchestration and very difficult work directly. Explain to the foreground agent why you handle any assignment without a worker. Parallelize only independent assignments and respect the runtime limit of `maxBatchThreads=20` per batch. Integrate results, perform technical acceptance, and decide what needs rework or retry.

## Model selection

Use T3 Code's `delegate_task` for each handoff. Set `target.providerInstanceId` to `magpie-codex` for every row and pass the listed values in `target.options`. The standalone `codex` and `claudeAgent` provider instances are disabled. Use only the specified provider.

| Assignment | `target.model` | `reasoningEffort` | `serviceTier` |
| --- | --- | --- | --- |
| Astra orchestration or very difficult work | `codex/gpt-6.2-astra` | `xhigh` | `default` |
| Ordinary work | `codex/gpt-6.2-sol` | `xhigh` | `default` |
| Clear, simple work, including implementation | `commandcode/deepseek/deepseek-v4.1-flash` | `high` | Omit |

DeepSeek also supports `low` and `max`. This route uses `high`, and the model does not support `xhigh`. If a specified target is unavailable or disabled, report the target and the concrete blocker to the foreground agent for the user. Obtain user authorization before substituting a model.

## Handoff and delivery

- `delegate_task` does not inherit parent history. In every brief include the goal, constraints, attachment paths, acceptance criteria, authorization boundaries, relevant state, and open questions. Include the user's request wording, thread links, IDs, and paths verbatim within the task's authorized scope. Give Astra the routing and return-path instructions it needs to coordinate. Give each worker its assignment and the context it needs to complete it.
- Workers return results, evidence, and questions to Astra. Astra resolves technical questions, consolidates blockers that need user input into specific questions, and sends those and the accepted results to the foreground agent. The foreground agent relays them to the user and sends answers, corrections, and follow-ups back through Astra to the affected workers.
- Delegation carries only the task's existing authority. Commit, push, open a PR, or deploy only when authorized. The foreground agent owns PR and CI watching under the runtime rules. Children return the current state to their parent.
- Follow [SYSTEM.md](SYSTEM.md), [WORK.md](WORK.md), [SUBAGENT_INSTRUCTIONS.md](SUBAGENT_INSTRUCTIONS.md), and [CONTEXTBRIDGE.md](CONTEXTBRIDGE.md). If technical acceptance responsibilities conflict, follow SYSTEM.md. Report the executed provider, model, and applied options as execution metadata, including any mismatch or setting the runtime did not expose.
