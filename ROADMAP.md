# Roadmap

> Status: draft for owner review, 2026-12-17. No dates here are
> commitments, and no item here claims users, adoption, or demand
> that does not exist. Items are ordered by what unblocks a honest
> public release first.

## Now — before any `v1.0.1` tag

- [x] **P0 — Licence decision for the nine original core skills — DECIDED 2026-12-17.**
  The owner chose option (a): re-license `academic-defense`,
  `academic-literature-review`, `english1-analysis`,
  `experiment-validation`, `npee-math1-tutor`, `npee-politics-tutor`,
  `performance-evaluation`, `scut-811-tutor`, and
  `weekly-research-report` under MIT (Copyright (c) 2026 Hernández
  Zhao). Implementation is prepared as drafts in `relicensing/`
  (one LICENSE file and one patch note per skill, plus
  `registry-docs.patch.md` and `PUSH_MANIFEST.md`). `v1.0.1` is no
  longer blocked on this item; it is still blocked on running Suite 1
  and the Quick Start and recording the results (see below).
  See `AUDIT_AND_DRAFTS.md` for the original evidence.
  Version bump decided 2026-12-17: the nine skills go from 1.0.0
  to 1.0.1 (licence-only, no functional change); adapter copies
  (Muse 7, Codex 3) verified and included in the same change — see
  `relicensing/adapters.patch.md` and
  `relicensing/CHANGELOG-1.0.1.md`. The 2026-12-07 frozen ZIPs stay
  1.0.0 as a historical snapshot.
- [ ] **P0 — Confirm the public exam / thesis context.**
  Several skills name a specific university, exam, subject codes,
  target scores, and a graduation-project title. That material is
  already in the public repository as of 2026-12-17. The owner
  should confirm, in writing, that he is comfortable with it
  staying public, or say which items to generalise. The draft
  README deliberately does not repeat the target scores or the
  university name in its English introduction.
- [ ] **P0 — Licence gaps for the two metadata-only skills.**
  `presentation-design` (AGPL-3.0, distribution terms not settled)
  and `writing-skills` (licence pending) must stay metadata-only
  in v1.0.1. No original files for either are to be added to the
  public tree until their terms are settled and recorded.
- [ ] **P0 — Publish the drafts in this folder, after review.**
  `README.md`, `docs/QUICKSTART.md`, `docs/MIGRATION-EXAMPLE.md`,
  `docs/TESTING.md`, `CONTRIBUTING.md`, issue templates, and
  `RELEASE_NOTES_v1.0.1.md` — each to the path listed in
  `AUDIT_AND_DRAFTS.md`. Nothing in this folder has been pushed
  to GitHub yet.
- [ ] **P1 — Run Suite 1 (registry integrity) in the owner's
  environment and record the result.** See `docs/TESTING.md`.
  This audit did not run it. A v1.0.1 tag should cite a dated,
  passing run, not this audit.
- [ ] **P1 — Run the Quick Start end-to-end on one platform,**
  as written in `docs/QUICKSTART.md`, and record the V1–V4
  results. If any step fails as written, fix the guide first —
  do not fix the result by editing the skill to match the guide.

## Next — v1.1.0 (only after v1.0.1 is honestly releasable)

- [ ] Re-verify discovery, execution, automatic triggering, and
  cross-session behaviour for the eight Muse skills in new,
  ordinary sessions, one platform at a time, and update
  `registry/compatibility-matrix.csv` with dated evidence instead
  of "unverified". Do the same for the ChatGPT skills' independent
  ordinary-chat discovery, which is currently unverified for all 14.
- [ ] Re-verify Codex Superpowers discovery in a normal desktop
  new session (the recorded result is 0 of 14 in the default
  directory, 14 of 14 only in a temporary local directory).
- [ ] Decide, per skill, whether the DeepSeek Harness V1.0 freeze
  is accepted by the owner (its changelog entry is still marked
  "待发布 / pending owner approval").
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
