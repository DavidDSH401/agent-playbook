# Subagent selection and delegation

Read SYSTEM.md first if it is not already loaded. Apply this guide to already-authorized delegation. Current runtime routing and restrictions take precedence.

## Select configuration

Before selecting a provider, route, or history inheritance, verify the destination may receive the data. Share only necessary task material. Inherit full history only when needed and appropriate for the destination.

1. Honor explicit assignments and compatible provider, model, effort, speed, and budget requirements within their scope, including related follow-ups. Apply the reasoning ceiling in SYSTEM.md to all routes and defaults.
2. Look up available models and options at dispatch. For open choices, honor compatible project and skill requirements and select the lowest-cost adequate configuration based on the assignment's ambiguity, impact, tools, context, and evidence needs. Count expected input, output, retries, parent rework, and latency alongside token price.
3. Choose the lowest adequate supported effort. Use `high` only when the complexity or failure impact justifies it. Inherit or omit an option only when its effective setting is known to meet the ceiling. Use the provider's documented effort mapping for differently named options. If compliance cannot be established, use another authorized route that meets the requirement, or handle the work directly if feasible.

Use configured pricing or authoritative provider data. Qualify unknown prices and latency, and use existing evidence to compare choices. Budget for all children and retries. Expand the worker set only for a concrete uncovered need or when independent parallel work improves expected total cost or delivery time. When following up, send the new facts and remaining assignment. Reuse completed evidence when it still covers the target and cancel obsolete work.

## Discover and apply actual capabilities

- Follow registered runtime documentation and the current catalog. In T3 Code, call `orchestrator_capabilities` before the first `delegate_task`, search for missing requested models, and refresh after relevant errors or provider changes as directed.
- Use exact catalog IDs for providers, models, and structured options. Check available effort, service tier, context, and tools. Reset incompatible inherited options through the runtime's supported controls. If the catalog exposes only levels above the ceiling, choose another eligible configuration.
- Default to standard priority when available. Premium or fast mode requires a user requirement or meaningful deadline benefit at understood cost. Apply supported sampling, context, or output controls while preserving evidence and error handling.

## Route and brief the task

- Use a route supporting the required participant, settings, execution, and isolation. For T3 Code, follow [T3CodeAgent.md](T3CodeAgent.md). Elsewhere use the active runtime's documented fields. Report unsupported explicit requirements.
- Give each child a bounded assignment with a goal, necessary inputs or references, scope, file ownership, deliverable, acceptance criteria, and limits. Share only the context the child needs and request the evidence or result required for integration. For shared writes, identify concurrent work, preserve others' changes, and assign nonoverlapping ownership or coordinate dependencies.
- Brief code reviewers with the baseline and scope required by [Code review and scoring](CODING.md#code-review-and-scoring). Request evidence-backed findings and set read-only permissions when the runtime supports them. For a delegated fix, send the findings the parent accepted for repair and the authorized scope.
- For parallel repository changes, include each starting revision, the target repository and branch, and the parent responsible for integration in the briefs. Before integrating, that parent confirms the destination and reconciles changes since the recorded revisions.
- When several participants rely on evolving decisions, use [CONTEXTBRIDGE.md](CONTEXTBRIDGE.md) to share decisions and resolve questions. Use the task brief for a self-contained assignment.
- Define coverage slices and cross-slice checks before dispatch. For comparisons, fix common requirements and evaluation criteria before results and preserve independent outputs. Bind verification or measurement to the target revision and method. Report coverage gaps.
- Parallelize only independent tasks. The parent integrates evidence, resolves disagreements, and verifies the integrated result against requirements. If children are unavailable, separate execution from self-review and report the method.
- At dispatch, submit the brief and required worker configuration through the interface that starts work. Use a matching task or run receipt to distinguish queued, running, and completed work. If dispatch is unclear, apply SYSTEM.md's action recovery rule before retrying.
- Retain task IDs separately from child thread IDs. Follow returned next actions and runtime completion, waiting, cancellation, and retry controls. Use required notifications without polling.

## Verify, recover, and report

- Verify the executed provider, model, and options against the selection when exposed. A mismatch leaves the explicit requirement unmet. Report mismatches and unexposed settings. Labels or separate runs alone cannot establish distinct providers or model families.
- Match each required assignment to an actual dispatch and inspect what that worker returned. For a required review, check which artifact or revision the reviewer examined, what they checked, and their findings or reasoned conclusion. Mark the assignment unverified if the dispatch, required worker identity, or substantive output cannot be confirmed.
- For unavailable explicit targets, inspect the catalog and error. Ask for an alternative only when it changes the requirement and continue independent work. For open choices, use supported equivalents and explain material substitutions.
- Diagnose authentication, quota, context, tool, and execution failures before blaming model quality. Respect denials and explicit selections. Retry only with a useful change and a narrower unresolved scope. Increase model capability or supported effort only within the reasoning ceiling, authorization, and budget. Stop at limits or concrete blockers and cancel unnecessary work.
- Report findings and label provider, model, and options as execution metadata. Follow SYSTEM.md for attribution.
