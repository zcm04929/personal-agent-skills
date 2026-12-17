# Roadmap

> Status: updated 2026-12-17 to the v1.0.2 state. `v1.0.1` and
> `v1.0.2` are released. No dates here are commitments, and no item
> here claims users, adoption, or demand that does not exist. Items
> are ordered by what unblocks an honest public release first.

## Done — released in v1.0.1 and v1.0.2 (2026-12-17)

- [x] **P0 — Licence decision for the nine original core skills — DECIDED 2026-12-17, released in v1.0.1.**
  The owner chose re-licensing under MIT (Copyright (c) 2026 Hernández
  Zhao). Nine LICENSE files were added, the nine core `SKILL.md` files
  and ten adapter copies (Muse 7, Codex 3) were updated to 1.0.1
  (licence-only, no functional change). The 2026-12-07 frozen ZIPs stay
  1.0.0 as a historical snapshot.
- [x] **P0 — Public exam / thesis context — DECIDED 2026-12-17, released in v1.0.2.**
  The owner chose to generalise: the target university and major code,
  the exam year, subject and total score targets, and the
  graduation-project title verbatim were removed from the skill texts
  and replaced with user-supplied placeholders. Eight skills moved
  1.0.1 → 1.0.2 (no functional change); skill IDs and directory names
  are unchanged. Earlier commits and the `v1.0.1` tag still contain the
  pre-generalisation text in Git history; no history rewrite was done.
- [x] **P0 — Public release documents published, released in v1.0.1.**
  `README.md` (bilingual), `docs/QUICKSTART.md`,
  `docs/MIGRATION-EXAMPLE.md`, `docs/TESTING.md`, `CONTRIBUTING.md`,
  issue templates, and the release notes were all pushed to `main`.
  The README was corrected the same day (a stale draft note and a
  stale version reference were removed).
- [x] **P1 — Suite 1 (registry integrity) run and recorded.**
  `tools/verify_registry.py` passes in plain and `--staged` modes on
  the release heads (27 canonical IDs, 46 deployments, 203 asset
  SHA-256 matches; `--staged` examined 240 blobs with no flagged
  credential patterns, forbidden or opaque files). The first run failed
  on stale tracked-assets hashes and was fixed before the `v1.0.1` tag.
  See `docs/TESTING.md`.
- [x] **P1 — Quick Start end-to-end, four platforms, 2026-12-17.**
  For `verification-before-completion`, discovery + V1–V4 all passed on
  Muse, DeepSeek Harness (blank-ws, DeepSeek-V4.1-Flash Max) and Codex
  (upstream Superpowers 6.3.0, GPT-6.3 Astra). On ChatGPT web (ordinary
  new chat, Instant): discovery failed both by name and with explicit
  + menu selection (the installed skill file was not read; the answer
  quoted upstream public text), V1 behaviour was correct but
  attribution to the installed skill is unconfirmed, V4 passed, V2/V3
  not run. Recorded in `registry/compatibility-matrix.csv` and the four
  platform acceptance docs.

## Still open

- [ ] **P0 — Licence gaps for the two metadata-only skills.**
  `presentation-design` (AGPL-3.0, distribution terms not settled)
  and `writing-skills` (licence pending) must stay metadata-only.
  No original files for either are to be added to the public tree
  until their terms are settled and recorded.
- [ ] Re-verify discovery, execution, automatic triggering, and
  cross-session behaviour for the remaining skills in new, ordinary
  sessions, one platform at a time, and update
  `registry/compatibility-matrix.csv` with dated evidence instead
  of "unverified". Only `verification-before-completion` has a dated
  2026-12-17 run on each of the four platforms; the other skills still
  rest on the 2026-12-07 freeze records.
- [ ] Re-verify Codex Superpowers discovery in a normal desktop
  new session (the recorded result is 0 of 14 in the default
  directory, 14 of 14 only in a temporary local directory). The
  2026-12-17 Quick Start run started Codex from the test directory
  itself, so the default-directory limitation was not re-tested.
- [ ] Add a second worked migration example, only if a second
  migration has actually been done and recorded — for example
  ChatGPT → DeepSeek Harness (copy as-is) or Muse → Codex — with
  its own before/after file list. Do not write a migration guide
  for a platform pair that has not been tried.

## Later — only when there is real evidence to report

- [ ] Collect real usage feedback: which skill, which platform,
  what task, what worked, what did not. Record it as dated
  evidence (issues, with the reporter's permission), not as a
  claim in the README.
- [ ] Accept external contributions only through the process in
  `CONTRIBUTING.md` (issue first, source + licence recorded
  before any text is added). Do not accept a contribution that
  bundles a new script, hook, or dependency without the separate
  review that process requires.
- [ ] Consider a Reserved platform (Gemini, Gemini CLI,
  Antigravity, Claude, Claude Code, DeepSeek, Doubao, WorkBuddy)
  for a real adapter only when there is a concrete use and a
  tested target format in hand. A reserved directory is not a
  promise, and this roadmap does not promise any of them.
- [ ] Revisit the upstream snapshots (Superpowers 6.3.0, 58/73
  files; wshobson single-skill subset; Anthropic pptx only) only
  when an upstream release changes something this registry
  actually uses. Do not chase upstream versions for their own sake.

## Explicitly not on this roadmap

- Buying stars, fabricating users or usage, inventing commit
  history, or presenting frozen / historical acceptance records
  as if they were run today.
- Turning the exam-preparation skills into a course, syllabus,
  or paid product.
- Adding an installer, a CI pipeline, GitHub Actions, webhooks,
  or automatic deployment without a separate, recorded owner
  decision (the current `.gitignore` and `docs/security-policy.md`
  already exclude Actions and webhooks without authorisation).
- Running the upstream `brainstorming` local server, or any
  upstream script that starts a service, installs dependencies,
  or touches a browser, as part of a release. Those files are
  distributed under MIT where applicable, but running them is a
  separate decision with its own review.
