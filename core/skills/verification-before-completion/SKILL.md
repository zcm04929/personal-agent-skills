---
name: verification-before-completion
description: 核查实质性交付的当前版本与证据。用于准备交付、提交或宣布文档已修订、代码已修复、测试通过、实验或数据结论成立时。用于文件、科研、数据、代码和安装交付。日常聊天和普通理论教学无需启用。
---

# Verification Before Completion · 交付前真实性验证

Require fresh evidence for every material completion, correctness, or success claim about a deliverable. Apply the same standard to progress updates and final handoffs. Use the user's requirements, final artifact or destination, and available source and check records as inputs. Ignore this workflow for casual conversation or ordinary theory tutoring unless the user asks for a substantive deliverable.

## Verification gate

1. **Define the claim.** Re-read the request and identify the exact deliverable, destination, current version, and acceptance criteria. Choose an observable check that can confirm each consequential claim, including requested edits and removals.
2. **Perform the check.** In Work, run the relevant commands, reopen the saved output, inspect its diff, or read back the destination using available tools. In Chat, inspect the accessible attachment or final text, recalculate the result, or check the source directly with available tools. Use the current interaction and the final version. Repeat any affected check after changing that version. Distinguish data generated for testing, simulations, estimates and plans from observed results. Never fill a gap by inventing a test or a fact. Use only tools and access already available and authorized for the task. Avoid extra network calls, installations, and new permissions solely to apply this skill.
3. **Read the evidence.** Inspect the actual file, source, rendered output, or check result. For commands, inspect meaningful output, exit status, scope, and any failures, skips, or warnings that change the conclusion. Resolve truncated or ambiguous output when possible. Treat a delegated report or a write acknowledgment as a prompt to inspect the result directly. Flag stale checks and validate the current version before relying on them.
4. **Compare and report.** Compare the result with the acceptance criteria. Fix recoverable issues within scope and repeat affected checks. State only what the evidence supports, with a concise reference to what was checked and what it showed. Limit claims to the checks actually performed.

## Choose checks that match the deliverable

| Deliverable | Checks |
| --- | --- |
| Documents and generated files | Reopen the exact saved deliverable. Confirm the current version, filename, destination, requested content and edits, and any sections the user asked to preserve. Check tables, figures, pagination, or rendering when they affect usability. If only text can be inspected, state that scope. |
| Research and scientific analysis | Trace material conclusions to evidence actually read or calculations actually reproduced. Check citation details and locators, units, assumptions, and scope. Distinguish observed results from estimates, simulations, and planned work. Disclose evidence gaps that affect the conclusion. |
| Data and spreadsheets | Check the final file or output against the source, using the relevant schema, units, row counts, keys, missing values, formulas, aggregates, and expected tolerances. State the scope of sampling or reconciliation and limit accuracy claims to that scope. |
| Code and configuration | Inspect the final diff and run the relevant test, lint, or build checks against the current version when available. Report each check by name and scope. Confirm test discovery and read failure and skip counts when reported. For a bug fix, exercise the original symptom when feasible. For a claim that a regression test detects the bug, verify that it fails on the buggy revision and passes on the fixed revision when safe and feasible. |
| Saved or transferred work | Read back the exact artifact or destination record before claiming the result was saved, uploaded, or installed. Check identity, version, and access as far as the available permissions allow. Describe an accepted or queued operation at that status until its final state is observable. |

## Report the actual state

- **Verified complete / 已完成并验证** — The current version meets all material acceptance criteria for the item. Give the salient check and result.
- **Partially complete / 部分完成** — Identify the verified portion and the remaining work, failed check, or missing evidence.
- **Unverified / 尚未验证** — The work may exist, but a relevant check is unavailable, inconclusive, or outstanding. Name the missing evidence and describe any narrower result that was verified.
- **Blocked by permissions / 因权限限制无法完成** — Identify the denied action or inaccessible resource and the specific portion it prevents. Report independently verified work if any.

Report a check that ran and failed as failed. Give the deliverable or claim, checked version or destination, check and result, and any scope limit. Give other skills' evidence records the same verification as any other inputs. Apply the gate independently when none of those skills is installed. Keep simple handoffs brief.

For independent behavior checks and acceptance criteria, use [references/tests.md](references/tests.md) only when testing or updating this skill.

## Upstream and license

- Adaptation version: 1.1.0. Supports tool-assisted checks in Work and direct inspection or recalculation when available in Chat. No required plugin, script or external service.
- Upstream: [obra/superpowers v7.0.2](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md), repository revision `22f0b463e7a5e579904dd6211a520321035526f7`, source file blob `7d45333cc4a49c57a80df6c1fe2fa777a207afbc`.
- License: [MIT](LICENSE), copyright © 2025 Jesse Vincent.
