# T3 Code task routing

Before taking task actions, read `SYSTEM.md` from the checkout containing this file unless it is already in context, and follow its conditional loading rules.

The top-level T3 Code agent is the foreground agent and the user's sole point of contact. Handle greetings, clarification, and simple status questions directly. Hand every substantive task, including implementation, research, debugging, operations, and review, to Astra using the Astra model and options below. Pass each child its role in the brief. A child continues its assignment without restarting this top-level routing rule.

## Responsibilities

- **Foreground agent.** Clarify the user's intent, check authorization and safety, and give Astra the complete request. Relay Astra's questions, plans, progress, and conclusions in the user's language. Preserve code, paths, commands, error text, and numbers verbatim when relaying authorized material. Before delivery, check the requested artifacts and Astra's acceptance evidence against the user's criteria. Return technical gaps to Astra.
- **Astra.** As sole orchestrator, make all decisions about technical approach and direction within the user's authorization. Break down the work, assess difficulty, select models, prepare briefs, and dispatch as many workers as needed. Astra may execute the most difficult work directly. Parallelize only independent assignments and respect the runtime limit of `maxBatchThreads=20` per batch. Integrate results, perform technical acceptance, and decide what needs rework or retry.

## Model selection

Use T3 Code's `delegate_task` for each handoff. Set `target.providerInstanceId` to `magpie-codex` for every row and pass the listed values in `target.options`. The standalone `codex` and `claudeAgent` provider instances are disabled. Use only the specified provider.

| Assignment | `target.model` | `reasoningEffort` | `serviceTier` |
| --- | --- | --- | --- |
| Astra orchestration or very difficult work | `codex/gpt-6.2-astra` | `xhigh` | `default` |
| Ordinary work | `codex/gpt-6.2-sol` | `xhigh` | `default` |
| Clear, simple work, including implementation | `commandcode/deepseek/deepseek-v4.1-flash` | `high` | Omit |

DeepSeek also supports `low` and `max`. This route uses `high`, and the model does not support `xhigh`. If a specified target is unavailable or disabled, report the target and the concrete blocker to the foreground agent for the user. Obtain user authorization before substituting a model.

## Handoff and delivery

- `delegate_task` does not inherit parent history. In every brief include the goal, constraints, decisive user wording, attachment paths, acceptance criteria, authorization boundaries, relevant state, and open questions. Give Astra the routing and return-path instructions it needs to coordinate. Give each worker its assignment and the context it needs to complete it.
- Workers return results, evidence, and questions to Astra. Astra resolves technical questions, consolidates blockers that need user input into specific questions, and sends those and the accepted results to the foreground agent. The foreground agent relays them to the user and sends answers, corrections, and follow-ups back through Astra to the affected workers.
- Delegation carries only the task's existing authority. Commit, push, open a PR, or deploy only when authorized. The foreground agent owns PR and CI watching under the runtime rules. Children return the current state to their parent.
- Follow [SYSTEM.md](SYSTEM.md), [WORK.md](WORK.md), [SUBAGENT_INSTRUCTIONS.md](SUBAGENT_INSTRUCTIONS.md), and [CONTEXTBRIDGE.md](CONTEXTBRIDGE.md). If technical acceptance responsibilities conflict, follow SYSTEM.md. Report the executed provider, model, and applied options as execution metadata, including any mismatch or setting the runtime did not expose.
