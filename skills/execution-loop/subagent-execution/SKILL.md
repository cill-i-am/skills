---
name: subagent-execution
description: Delegate bounded support work without replacing the delivery owner or orchestrator. Use for focused investigations, implementation subtasks, runtime probes, spec checks, or exceptional risk review.
---

# Subagent Execution

Use subagents as bounded support, not as authority owners. One delivery owner remains accountable under the project's execution policy, regardless of the chosen record store. Use only delegation that the current request and host tools authorize; do not infer permission to create separate user-visible tasks.

## Good Uses

- bounded codebase investigation
- isolated reproduction or debugging help
- read-only spec, security, architecture, or simplicity review
- read-only browser or runtime checks for user-facing changes
- independent implementation subtask with a clear file owner
- CI failure triage where multiple checks can be inspected in parallel

For broad system decisions, delegate independent assessments and require
evidence for the trade-offs. Keep the user conversation and final decision
with the accountable owner. Honor the requested model and effort; report
unavailability instead of switching silently.

## Prompt Shape

Give each subagent only the context it needs:

- issue/PRD summary or acceptance criteria
- exact scope and files, if known
- constraints and out-of-scope boundaries
- whether it is read-only or may edit
- required verification commands for edit agents
- local URL, preview URL, dev command, target flows, viewports, or focused test
  subset for runtime verification agents
- expected output format

Context inheritance depends on the delegation tool and chosen settings. Supply the exact files or minimal raw artifacts needed for the subtask. Avoid giving them your intended answer
when the goal is independent review.

## Batch Contract

Before spawning a batch, define each subagent's role, file or artifact scope,
authority, stop condition, and expected output. Do not assign two edit-capable
subagents to the same files at the same time. If work overlaps, serialize it or
make one subagent read-only.

## Defaults

- Review/spec subagents are read-only.
- Investigation subagents should return evidence, not opinions.
- Runtime verification subagents may click, type, refresh, and inspect local or
  preview targets, but must not edit files or mutate production/provider state.
- Edit subagents must own a narrow file set and report their diff plus checks.
- The controller verifies results before acting on them.
- Subagent output is advisory until the controller checks it against source,
  tests, authoritative work-item/spec context, or the current diff.

## Stop Conditions

Stop delegating and escalate to the worker/orchestrator when:

- a subagent is blocked twice on missing context
- the needed change leaves the issue scope
- tests fail repeatedly without root cause
- the authoritative work item, PRD, or architecture direction appears stale
- a decision affects product behavior, data shape, cost, security, or provider state

Completion criterion: every subagent result is either accepted with local
verification, rejected with a reason, or converted into a blocker/follow-up that
the worker or orchestrator owns.
