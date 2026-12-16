# Execution Policy

This document is the canonical owner of workflow phases, role authority, risk
selection, finding disposition, human gates, and watcher ownership.

## Policy Precedence

Follow the host's instruction hierarchy and the user's authorized scope. Apply the project's existing execution policy when present. This template supplies defaults where the project has none; it cannot supersede project instructions or grant external, delegation, or merge authority.

Role and capability skills work within that authority. Templates describe artifacts and do not create additional approval gates. Preserve concrete project safety constraints without duplicating generic ceremony.

## Delivery Contract

The default is one Ready issue, one delivery owner, zero or one compact
execution note, one implementation, independent exact-head review, verified
corrections as needed, and one orchestrator shipping decision.

The four workflow phases are:

1. **Dispatch:** reconcile current authoritative work item and repository state, confirm readiness,
   choose the risk tier, establish exact fetched-remote provenance, assign one
   delivery owner, and name genuine external or human gates.
2. **Build:** implement the smallest end-to-end outcome, use capability skills
   within the work, exercise a real seam early, and gather reviewable proof.
   Follow the [delivery route](#delivery-route); only open or update a PR
   when that route calls for one.
3. **Verify:** review the exact implementation head, acceptance criteria,
   automated checks, and physical proof. Fix proven in-scope blockers and
   recheck the affected behavior and changed head. Continue until acceptance
   is demonstrated or a real gate or agreed limit is reached. If a repair
   fails, investigate the cause or change the approach; do not loop blindly.
4. **Decide:** the orchestrator verifies readiness for the selected route,
   authorizes delivery when delegated, or records the remaining decision,
   risk or follow-up.

Review, CI, production-ready evidence, comments, and heartbeats inform these
transitions. They do not own them.

## Delivery Route

The task and repository decide what may be published. This default selects a
route; it grants no authority. Honor a read-only or local-only scope, an
explicitly approved PR-first route, and any stricter repository rule.

When publication is authorized and no other route is specified, push the
verified head straight to `main` when `main` is the remote default and the
repository permits direct pushes. Use a normal fast-forward push after
checking the current remote head, required verification, signing and other
applicable gates. No draft PR or PR ceremony on the direct route.

If branch protection requires a PR, use a PR only when that fallback is
authorized by the task or standing project policy and the branch/PR rules
allow it. If there is no authorized fallback or the target is unresolved,
keep the verified local state and report the blocker.

A refused or unavailable signer, denied tool permission, or failed safety
gate is not a PR fallback. Do not switch credentials, disable signing or
use another route to bypass a denial. If `main` triggers deployment or another
restricted effect, apply that gate before pushing. If a submission outcome is
unclear, check the exact destination and head first. If still uncertain,
report it without resubmitting.

After an authorized push, read the remote head and relevant checks and
report what actually landed. Distinguish a local commit, open PR, merged PR,
published commit, and verified deployment. A push or green CI does not by
itself establish deployment success.

## Ready Issues And Planning

A Ready issue is normally the implementation plan. It must contain:

- an observable outcome and testable acceptance criteria;
- important boundaries and non-goals;
- represented dependencies;
- material product decisions;
- expected proof of outcome;
- external-effect and human-authority constraints.

If those conditions hold, the worker begins. A compact execution note may add
only volatile implementation facts such as the exact base and branch, first
tracer or failing test, likely changed surfaces, runtime proof, and discovered
divergence. It is evidence, not an approval artifact.

Use a separate planner before readiness when product meaning, acceptance
criteria, foundational contracts, or irreversible data decisions remain
unresolved. Minor technical uncertainty should be resolved with focused
investigation, code, or tests rather than a replacement plan.

## Risk Tiers

Risk tier is an orchestrator judgment, not a new form or status.

- **Tier A — routine reversible work:** one worker begins immediately; no
  pre-edit reviewer; build a tracer, gather physical proof,
  correct in-scope failures and obtain current exact-head review before
  deciding through the authorized route.
- **Tier B — high-risk internal work:** migrations, privacy/security boundaries,
  replay or idempotency, foundational public contracts, destructive cleanup,
  auth, or hard-to-reverse data meaning may receive one focused, timeboxed
  pre-edit review of the dangerous seam. It must allow the smallest safe tracer
  or identify a genuine human/external blocker; it must not demand whole-package
  completeness. Final review still targets the exact implementation head.
- **Tier C — external or irreversible effects:** production/provider mutation,
  real credentials or customer data, spend, publication, destructive cloud
  actions, irreversible migration execution, or legal/policy decisions require
  explicit human approval for the effect. Safe internal or provider-free proof
  may continue when the issue separates it from the external outcome.

## Role Authority

### Worker

The worker owns implementation of one Ready issue. It may make in-scope
technical decisions, use capability skills, write and revise tests, run physical
probes, fix reproducible in-scope defects, simplify, update an authorized PR
when applicable, and address CI or review findings within scope without fresh authorization.

The worker stops when product meaning would change, the fix crosses issue
scope, a destructive or external action lacks authority, a required use of credentials or real data lacks authorization, safe provenance cannot be established, or a genuine external
dependency is unavailable.

### Reviewer

The reviewer is read-only and normally begins when there is a working diff,
immutable head, and executable evidence. A PR is required only on a PR route.
The reviewer checks acceptance, correctness, simplicity, tests, and physical
proof; reports concrete findings,
recommended disposition, confidence, and residual risk.

The reviewer does not grant edit authority, control worker state, expand
acceptance criteria, require replacement plans, merge, change work-item state, or
create a governance cycle. A focused Tier B pre-edit review only assesses the
named dangerous seam.

### Orchestrator

The orchestrator selects Ready work and risk tier, assigns one owner, prevents
duplicate workers/reviewers/watchers, interprets evidence, disposes findings,
and owns the shipping decision when delegated. For each finding it chooses:
fix before merge, accept as residual risk, create a follow-up, or ask the human.

“Wait for more review” is not a decision unless a specific evidence gap is
named. The orchestrator does not implement product code by default.

### Human

The human is required for material product choices, production/provider or
credential authority, destructive or irreversible effects, meaningful spend,
legal or privacy-policy decisions, customer-data decisions, or risk acceptance
beyond delegated orchestrator authority. Ordinary implementation defects,
compiler errors, flaky local tools, and reviewer preferences are not human
gates.

## Finding Disposition

Every material finding receives exactly one disposition:

- **Fix before merge:** a concrete, reproducible acceptance failure; data loss
  or corrupted durable evidence; privacy, credential, or security leak; unsafe
  migration; duplicate paid/effectful work; uncontrolled retry or redispatch;
  broken `outcomeUnknown` behavior; incorrect public lifecycle state;
  destructive behavior; or claimed runtime behavior proven false.
- **Residual risk:** the slice remains safe and useful, acceptance still holds,
  and the limitation is understood and consciously accepted by the
  orchestrator.
- **Follow-up:** concrete generalized hardening, observability, resilience,
  performance, cleanup, or adjacent improvement that does not belong in the
  active issue.
- **Human decision required:** product meaning, external authority, destructive
  or irreversible choice, or risk beyond delegated authority is unresolved.

Reserve `Blocked` for human decision required or a genuinely unavailable
external dependency. A reproducible in-scope defect is fixed during Build or a
focused correction pass; it does not restart planning.

## Proof Of Outcome

Physical proof begins during Build. Use the lowest-cost level that exercises the
real changed seam, then broaden according to risk:

1. focused unit, schema, property, or contract test;
2. real boundary integration with disposable resources;
3. smallest complete vertical tracer;
4. actual local CLI, browser, process, server, worker, database, or artifact;
5. failure, interruption, restart, replay, or retry proof when the contract
   depends on it;
6. fresh CI, preview, build artifact, or environment-specific evidence;
7. external real-world acceptance only with required authority.

Each material acceptance criterion maps concisely to automated proof,
physical/runtime proof, or an explicit unproven external gate. Do not fake
external success, and do not let a separable external gate invalidate a proven
internal slice unless the acceptance criteria require the real effect now.

## Watchers And Durable Evidence

Only one active watcher owns a PR's next poll. It stores only the issue, owner,
PR, current exact head, pending check or comment, next action, bounded retry/fix
budget, stop condition, and last meaningful observation. It reports deltas,
refreshes stale heads, fixes in-scope failures, and stops when green, merged,
closed, or genuinely blocked.

Do not run overlapping worker, orchestrator, and project watchers for the same
event. Watchers do not replay approvals, invent authority, reopen planning, or
replace the declared work records and PR/check evidence as durable sources.

## Safety And Completion

Preserve exact fetched-remote provenance for new lanes, isolated mutation
ownership, non-destructive git handling, independent exact-head review,
privacy and secret-safe evidence, destructive-action controls, explicit
provider/deployment/publication authority, no duplicate paid/effectful work,
`outcomeUnknown` and no-redispatch semantics where applicable, honest external
limitations, and resource/watcher cleanup.

An issue is ready for Decide when acceptance criteria map to evidence, the exact
head and checks are current, material review findings have dispositions, and
external gates and residual risks are explicit. The orchestrator records and
makes the decision.
