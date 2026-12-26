---
name: independent-checker
description: Independently challenge a material implementation claim using the real entry point and pinned evidence. Use for high-risk timing, state, data, contracts, recovery, or misleading UI/evidence; skip routine low-risk edits and redundant review.
---

# Independent checker

Make the outcome more trustworthy without creating another development phase. The coordinator owns acceptance and integration; the checker supplies independent evidence, not permission to ship. Use an existing independent reviewer for this job when available.

**Coordinator.** Choose the smallest important acceptance claim that could be false despite passing existing tests. Freeze the original brief, criteria, exact base and candidate (commit/tree or patch digest), runnable fixtures, allowed actions and a time budget. Give a fresh authorized reviewer the brief, entry point and raw artifacts, not the builder's verdict or suspected defect. Include a matched good control and known-bad baseline where practical; hide their labels if feasible. Run in parallel with independent owner work when possible.

**Checker.** Check artifact identity before and after. Use a disposable isolated copy, scratch space and synthetic fixtures; keep external effects outside scope. State whether read-only access is enforced or requested by instruction. Do not edit the implementation, change requirements, modify real data, or cross permission boundaries. Exercise the actual user or API/CLI entry point and observe its result, not just a passing test count. Declare what would falsify the claim, then try one additional bounded in-scope interaction if it could expose a distinct failure.

Return verdict (pass, reproducible defect, or inconclusive), exact steps/command, expected and actual behavior, artifact identity, evidence paths, timing, and untested limits. Separate matched controls, new probe and incidental findings; never treat missing evidence as a proved defect.

**Coordinator.** Reproduce material new findings before disposition; count each distinct defect once. Fix proven in-scope failures through the delivery owner; verify corrections against the changed artifact. Do not restart planning or repeat a review without a named gap. Record genuine new defects, false blocks, human interventions, reviewer elapsed time and added critical-path wait. Count a feature as verified only against the accepted artifact; distinguish local proof from confirmed delivery.

Apply this selectively as the normal high-risk verification path, not a mandatory extra gate, architecture change, dependency, persistent process, or excuse to delay straightforward work. When an independent reviewer cannot be used, perform the strongest authorized direct checks and disclose the independence gap.
