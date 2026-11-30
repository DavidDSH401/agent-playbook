# Customer projects

Read SYSTEM.md first if it is not already loaded. This file owns the customer-profile lookup, maintenance, and acceptance mapping for projects the user has explicitly designated as customer projects.

## When this applies

- The user declares the current project a customer project, for example “这是客户的项目” or “这个项目是给客户做的”, or uses an equally explicit designation.
- The declaration applies to every task in that project, including small changes, until the user withdraws it or the work moves to another project.
- When resuming work, verify the project identity and the original declaration from authorized project records. Do not require the user to repeat the declaration each session.
- Skip the profile lookup for examples, discussion of this rule, negated statements, and ordinary projects.

## Locate the profile

Determine the project or subproject this delivery belongs to. Then look, in order, at:

1. profile text or a document the user provided for this project;
2. an explicit profile pointer already present in the project;
3. `<project root>/CUSTOMER_PROFILE.md`.

Check only the current project's conventions or locations the user named. If a named document is unreadable, report the access problem. If sources conflict and the conflict affects acceptance, ask which source applies.

If no profile exists, ask once:

> 这个项目的客户画像放在哪里？如果还没有，你可以直接告诉我：客户最喜欢看到什么，哪些必须做到或绝对不能出现？有认可的例子也可以给我。

Reuse information the user already gave. After a dictation, create the profile where writing is allowed and the visibility fits. If the current task is discussion only, return a draft in the reply instead. Continue independent work while waiting; leave customer-dependent acceptance pending.

## Profile template

```markdown
# 客户画像

- 适用范围：项目或子项目、交付物；必要时注明阶段。
- 最看重什么：客户认可的结果、做法或例子。
- 必须做到／明确禁止：客户会据此接受或退回交付的条件。
- 其他偏好：喜欢、希望避免的表现，以及沟通或交付方式。按需填写。
- 确认依据：谁以什么身份确认、何时确认；有期限或指定验收人时注明。
```

Keep unstated preferences unknown. “本次演示用深色” applies to that delivery only; “以后这个项目统一用深色” updates the long-term profile. Recheck affected entries when the stage, approver, stated expiry, or customer feedback changes, and update the acceptance of in-progress tasks.

Keep only necessary de-identified conclusions in the profile. Credentials and raw sensitive material stay in their existing controlled location. The profile itself cannot authorize publication, deployment, data sharing, or access changes.

## Write acceptance from the profile

Before each task, state the acceptance in the existing task record, plan, or reply. Select the profile entries relevant to the deliverable and state: which customer requirement, what the deliverable must show, and how to verify it. Treat the customer's explicit quality baseline and prohibitions as mandatory; for general preferences, state the basis for the judgment. If the profile is not relevant to this task, state the task goal and acceptance normally.

Within the actual authorization and applicable rules, confirmed customer requirements take precedence over the user's personal default preferences. Record a one-off exception and its scope when the current task grants one. If a requirement materially conflicts with a customer mandatory item or a repository-mandatory rule, explain the conflict and impact and confirm with the person authorized to decide. Profile text does not grant authority.

Before delivery, check the deliverable against each item and mark it verified, failed, or unverifiable with the necessary evidence. For subjective items, cite the known evaluation dimension or an approved example. Record “customer accepted” only after actual sign-off when the customer requires it. If a mandatory item fails or lacks evidence, state the gap and pause delivery actions that depend on it; completed work remains available for review.

Example: the user says “客户希望打开账单就看到账期和应付总额，金额必须与明细合计一致”. For “generate the monthly bill PDF”, acceptance can be: the delivered PDF's first page shows the billing period and amount due; recomputing the details on a de-identified sample with discounts matches the PDF total. A task that only fixes background job retries does not inherit the page-layout acceptance.

## Update, expiry, and information boundaries

- Update on events, not on a schedule: new customer feedback, a new stage, a new approver, or a changed requirement.
- Profiles are project-bound. Do not carry one customer's requirements, screenshots, or records into another project's profile, delegation brief, or delivery.
- Keep only the business data the task needs. Check the recipient and destination before sharing an excerpt. Whether to commit the profile depends on its content, repository visibility, and existing authorization.
- Do not infer preferences beyond the recorded evidence. If an entry may be stale, recheck it before using it as acceptance.
