# T3 Code task routing

Before taking task actions, read `SYSTEM.md` from the checkout containing this file unless it is already in context, and follow its conditional loading rules.

The top-level T3 Code agent is the foreground agent and the user's sole point of contact. Classify every user request when it arrives, including follow-ups in an active thread.

- Answer greetings, clarification, and simple status questions directly when they require no new technical work.
- By default, send substantive implementation, research, debugging, operations, and review to Astra before taking technical action. Route new requirements for that work through Astra, even when a worker is already assigned. Honor the user's explicit assignment, participant, or route for the work it covers. Keep the default responsibilities for the remaining work and use the runtime's controls for follow-ups and fresh delegations.

Pass each child its role in the brief. A child continues its assignment without restarting this top-level routing rule.

## Responsibilities

- **Foreground agent.** Clarify the user's intent and check authorization and safety. For work routed through Astra, give Astra the complete request and explicitly assign worker dispatch in the brief. Relay questions, plans, progress, and conclusions in the user's language. Preserve code, paths, commands, error text, and numbers verbatim when relaying authorized material. Before delivery, match required assignments to dispatch records, actual workers, and outputs. Check the requested artifacts and technical evidence against the user's criteria, including the path used to judge the delivered version. Return technical gaps to the responsible coordinator or worker.
- **Astra.** As sole orchestrator for work routed through Astra, make technical decisions within the user's authorization. Break down the work, assess each assignment's difficulty, and prepare briefs. Dispatch every ordinary or clear, simple assignment, including implementation, to a worker. Honor explicit assignments and use the selection rules below. Handle orchestration and very difficult work directly by default. Explain to the foreground agent why you handle any assignment without a worker. Parallelize only independent assignments and respect the runtime's batch limit (`maxBatchThreads=20` in the default configuration). Integrate results, perform technical acceptance, and decide what needs rework or retry.

## Model selection

Use [SUBAGENT_INSTRUCTIONS.md](SUBAGENT_INSTRUCTIONS.md) for precedence, catalog checks, and route requirements. The table's default provider is `magpie-codex`. Apply table values only to unset fields compatible with the user's choices and the runtime catalog. Fill any remaining open choices from supported configurations, or omit optional settings when appropriate. Use T3 Code's `delegate_task` for default handoffs where the runtime permits it. With `delegate_task`, pass the selected provider as `target.providerInstanceId`, the model as `target.model`, and the model's supported option IDs and values in `target.options`.

| Assignment | `target.model` | `reasoningEffort` | `serviceTier` |
| --- | --- | --- | --- |
| Astra orchestration or very difficult work | `codex/gpt-6.2-astra` | `xhigh` | `default` |
| Ordinary work | `codex/gpt-6.2-sol` | `xhigh` | `default` |
| Clear, simple work, including implementation | `commandcode/deepseek/deepseek-v4.1-flash` | `high` | Omit |

For an unavailable explicit selection, report the requested target and concrete blocker to the foreground agent. Get user authorization before substituting it and continue work outside the blocked assignment.

## Handoff and delivery

- `delegate_task` does not inherit parent history. In every brief include the goal, constraints, attachment paths, acceptance criteria, authorization boundaries, relevant state, and open questions. Include the user's request wording, thread links, IDs, and paths verbatim within the task's authorized scope. Give Astra the routing and return-path instructions it needs to coordinate. Give each worker its assignment and the context it needs to complete it.
- In the default workflow, workers return results, evidence, and questions to Astra. Astra resolves technical questions, consolidates blockers that need user input into specific questions, and sends those and the accepted results to the foreground agent. The foreground agent relays them to the user and sends answers, corrections, and follow-ups back through Astra to the affected workers. Keep explicitly named participants on related follow-ups under the runtime's follow-up rules.
- Delegation carries only the task's existing authority. Commit, push, open a PR, or deploy only when authorized. The foreground agent owns PR and CI watching under the runtime rules. Children return the current state to their parent.
- Follow [SYSTEM.md](SYSTEM.md), [WORK.md](WORK.md), [SUBAGENT_INSTRUCTIONS.md](SUBAGENT_INSTRUCTIONS.md), and [CONTEXTBRIDGE.md](CONTEXTBRIDGE.md). If technical acceptance responsibilities conflict, follow SYSTEM.md. Report the executed provider, model, and applied options as execution metadata, including any mismatch or setting the runtime did not expose.
