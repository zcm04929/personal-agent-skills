# Contributing

> This is the public-facing contribution guide (draft, 2026-12-17;
> updated 2026-12-17 after the owner's licensing decision).
> It replaces the short existing `CONTRIBUTING.md`, which described
> only the owner's internal workflow. If you are the owner, read the
> licensing note in the README before accepting any contribution:
> on 2026-12-17 the owner re-licensed the nine original core skills
> under MIT (Copyright © 2026 Hernández Zhao), each with its own
> LICENSE file. The nine skills are version 1.0.1 (licence-only
> change from 1.0.0, 2026-12-17; no functional change). A contribution still does not change any skill's
> licence — a licence change is a separate change, agreed separately.

## Who can contribute, and what counts

Anyone may open an issue. A contribution is a proposed change to
this repository — a new skill, a fix to an existing skill, a
migration to a new platform, a test case, or a documentation fix.
It is **not** a request to run code, install software, or change
the owner's personal study plan.

## Before you write anything: open an issue first

1. Open an issue using the bug-report or feature-request template
   (`.github/ISSUE_TEMPLATE/`).
2. Say what you want to change, why, and what evidence you have
   that it is needed. For a new skill, say which platform(s) you
   have actually tried it on.
3. Wait for the owner to agree the change is in scope. Do not open
   a pull request for a skill, a platform adapter, or a licence
   change without that agreement.

## Source and licence — required for every change

Every skill in this repository must be traceable to a source, a
version, and a licence. Before any text is added, record all three:

- **Source:** where the text came from — written by you for this
  repository, adapted from a named upstream project at a fixed
  revision, or copied from an upstream file at a fixed revision.
  Give the upstream repository URL and the exact revision (commit
  or tag), not "the latest version".
- **Licence:** the licence that covers the text you are submitting,
  and a licence file where the registry says one belongs. If you
  do not have the right to share the text under a licence
  compatible with this repository, do not submit it.
- **Registry update:** add or update the rows in
  `registry/skills.csv`, `registry/deployments.csv`, and
  `registry/upstream-sources.csv` (as applicable), including the
  file hash of the text you are submitting. A skill without a
  registry row is not a contribution to this repository; it is an
  untracked file.

Existing skills already carry their own licence notes in their
`SKILL.md` files (for example, "MIT", "Apache-2.0", "AGPL-3.0",
"licence pending"). Do not change
a skill's licence note as a side effect of editing its text.
A licence change is a separate change, agreed separately.

## How to propose a change

1. Work on a branch, not on `main` directly.
2. Edit the canonical text in `core/skills/<skill-id>/` first, if
   the change is to the skill itself. Platform adapters in
   `adapters/` follow from the canonical text; do not edit an
   adapter and leave the canonical text unchanged, unless the
   change is genuinely platform-specific (for example, a folder
   rename or a metadata file) — in which case say so in the
   pull request.
3. Keep the change small and reviewable: one skill, one platform,
   or one document per pull request.
4. Do not retype a skill from memory, and do not "improve" a
   skill's workflow while migrating it to another platform.
   Migration is a format change; a workflow change is a separate
   change to the canonical text first.
5. Do not include credentials, session files, account configuration,
   original experiment data, unpublished work, or real personal
   logs. Synthetic test data only — see `tests/fixtures/README.md`.
6. Do not include the frozen ZIPs, a virtual environment, a
   dependency cache, or a build artifact. The `.gitignore` already
   excludes those; if your change needs one, stop and open an
   issue instead.

## Before you submit: run the checks

Run these from the repository root, in your own environment, and
record the results in the pull request. This audit did not run
them; a passing result must be yours, dated, and reproducible —
see `docs/TESTING.md` for the full process.

```sh
python -B tools/verify_registry.py
python -B tools/verify_registry.py --staged
```

Also check, by hand, before submitting:

- [ ] The staged diff contains only the files you intended to change.
- [ ] Every new or changed skill has a source, a version, and a
      licence recorded (see above).
- [ ] No third-party licence or attribution was removed or changed.
- [ ] No private material (credentials, sessions, personal data,
      original experiment data) is in the diff.
- [ ] If the change touches a skill's behaviour, its
      `references/tests.md` cases still make sense, and you have
      run at least one of them by hand in a new session and
      recorded the result.

## Scripts, hooks, MCP, and dependencies need a separate review

Adding a text skill does **not** authorise running code. A change
that adds or changes a script, a hook, an MCP server, an
orchestration step, or a dependency (including a lock file) needs
a separate review, agreed in its own issue, before it is submitted.
That review must cover: what the code does, what permissions it
needs, what it can touch (files, network, browser, git), and how
to verify it without running it blindly. The upstream
`brainstorming` local-server scripts in this repository are an
example of material that is distributed under its upstream licence
but must not be run as part of accepting a contribution.

## What the owner will do

- Acknowledge the issue, agree or decline the scope, and say what
  evidence is needed.
- Review the pull request against the registry (source, version,
  licence, hash) and the test evidence you recorded — not just
  against whether the text reads well.
- Keep the frozen versions frozen: a change to a frozen skill is
  recorded as a new version with its own hash and date, not as a
  silent edit to the frozen text.

## Code of conduct (short version)

Be specific, be honest about what you did and did not verify, and
do not present someone else's work, a historical result, or a
synthetic example as your own or as a current measurement. If you
are unsure whether something may be shared, ask in the issue
before submitting it.
