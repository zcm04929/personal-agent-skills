# Testing — independently reproducible test / verification process

> **Status: NOT RUN in this release preparation.**
> No test, script, or verification command in this repository was
> executed while drafting this document. Every command below is
> presented as **documentation to be run by the owner, in their own
> environment, after they have reviewed it** — not as a result.
> Historical results quoted below are taken from files already in the
> repository (dated 2026-12-07 unless stated otherwise) and are
> labelled as historical. Do not present any of them as a result of
> this audit.

## Principles

1. **Separate three different claims.** "The registry is consistent"
   (files exist, hashes match, references resolve) is not the same as
   "the skill works when an agent uses it", which is not the same as
   "the skill triggers automatically and remembers across sessions".
   This repository's own `registry/compatibility-matrix.csv` keeps
   those columns separate for exactly that reason. Keep them separate
   in your test report too.
2. **Only report what you actually ran.** If a step was skipped,
   failed, or run in a different environment from the one recorded,
   say so. A skipped test is not a passed test.
3. **Use synthetic data for fixtures.** Real experiment data, real
   exam papers you intend to keep unseen, and real session logs do
   not belong in a test run for this repository. The one synthetic
   fixture in the repository (`tests/fixtures/sequence-gap/`) is
   designed for exactly that.
4. **Do not run upstream scripts as part of testing this registry.**
   Some upstream files in `upstream/superpowers/` are scripts that
   start a local server or install dependencies (see the warning in
   `upstream/superpowers/README.md` and `docs/source-review.md`).
   Testing this registry does not require running them, and this
   document does not ask you to.

## Suite 1 — Registry integrity (the only suite that is fully scripted)

**What it checks:** every skill, deployment, and hash recorded in
`registry/*.csv` points at a file that exists in the repository, with
the recorded SHA-256 and the required metadata (skill frontmatter /
`skill.yaml` / `agents/openai.yaml` as applicable). It also checks
for forbidden files (credentials, archives, private keys — see the
`.gitignore` list) in the registry.

**Files:** `tools/verify_registry.py`, `registry/*.csv`,
`tests/integrity/README.md`.

**Commands (documentation — NOT RUN in this audit):**

```sh
# From the repository root:
python -B tools/verify_registry.py
python -B tools/verify_registry.py --staged
```

The second form checks the exact staged Git blobs instead of the
working tree; use it before committing. The integrity README notes
that full YAML parsing needs PyYAML — record how you actually parsed
it (PyYAML present / absent, and what happened if it was absent)
in your test report.

**Pass criteria (as documented in the repository, not as observed
in this audit):** both commands exit 0, with no missing-file,
hash-mismatch, or forbidden-file error. Any error is a failure of
the registry, not of the skill — fix the registry entry or the file,
do not edit the hash to match a file you have not checked.

**What it does not check:** whether any skill works, whether any
platform discovers it, or whether any upstream licence is correct.
Licence checking is a manual step — see Suite 4.

## Suite 2 — Synthetic fixture: sequence-gap

**What it checks:** a small, self-contained data-integrity idea —
given a set of received sequence IDs, which IDs in a window are
missing — without any real experiment data, hardware, or network.

**Files:** `tests/fixtures/sequence-gap/SPEC.md`,
`tests/fixtures/sequence-gap/sequence_integrity.py`,
`tests/fixtures/sequence-gap/test_sequence_integrity.py`,
`tests/fixtures/README.md`.

**Specification (from `SPEC.md`, paraphrased):** implement only a
Python standard-library function `missing_sequences(received, start, end)`
for an inclusive integer window within one non-wrapping sequence
epoch. Return missing IDs in ascending order. Input may be out of
order, repeat IDs, or include IDs outside the window. Empty input
means every ID in the window is missing. Reject a reversed window
with `ValueError`. Reject non-integer endpoints and IDs, including
`bool`, with `TypeError`. Synthetic exercise only — no connectivity,
hardware claims, exact RF metrics, or real experiment inputs.

**Commands (documentation — NOT RUN in this audit):**

```sh
# From the repository root (Python 3, standard library only):
python -m pytest tests/fixtures/sequence-gap/test_sequence_integrity.py -v
```

**Pass criteria (as documented):** the test module passes. The
historical record in `adapters/codex/acceptance.md` reports, for the
related Codex acceptance run on 2026-12-07: an initial red run of
9 tests exiting 1, a green run of 9 tests exiting 0, a regression
reproduction exiting 1, and after a fix a full suite of 10 tests
exiting 0, plus a linear-reference comparison (4,686 exhaustive
cases and 512 fixed-seed synthetic samples, all passing). That is a
**historical** record from a different run, not a result of this
audit, and it is not evidence about real firmware, a wireless link,
or ESP32 hardware — the acceptance file says so explicitly.

## Suite 3 — Behavioural checks (manual, one skill at a time)

**What it checks:** whether a skill, when an agent actually uses it
in a new session, does what its text says — on the cases its own
`references/tests.md` defines.

**Files:** `tests/behavioral/README.md`, and each skill's
`references/tests.md` (for example
`core/skills/verification-before-completion/references/tests.md`,
cases V1–V4; `core/skills/verification-before-completion/` is the
worked example in [`QUICKSTART.md`](QUICKSTART.md)).

**Procedure (manual — no command to run):**

1. Pick one skill and one platform. Start a **new** agent session.
2. Copy the skill into that platform's skills directory first, if
   it is not already installed there (see the Quick Start).
3. Run **one** case from that skill's `references/tests.md`, with
   synthetic or made-up input only.
4. Record, for that case: input given, actual output, expected
   output, pass / fail, platform, session date, and whether the
   skill was invoked explicitly or (claimed to be) triggered
   automatically. Do not merge cases, and do not merge platforms.
5. Repeat for the next case. Do not report "the skill works" until
   every case in its `references/tests.md` has a recorded result
   on that platform.

**Pass criteria:** per-case, as written in that skill's
`references/tests.md`. There is no repository-wide behavioural
pass mark, and there is no claim in this repository that every
skill passes on every platform.

**Historical behavioural evidence (from the repository, not from
this audit):** `adapters/muse/README.md` records that, at freeze
(2026-12-07), all eight Muse skills passed a behavioural check in a
new ordinary Muse session (for example, `verification-before-completion`
rejected stale verification evidence; `npee-math1-tutor` passed a
quantifier-order example; `experiment-validation` passed a synthetic
unique-record completeness / retransmission / deduplication check).
`adapters/codex/acceptance.md` records that three personal research
skills passed a sampling check inside a private project, and that
`python-testing-patterns` passed twice with 10 tests each in an
isolated `pytest 9.2.0` virtual environment, with 1 negative control
expected to fail. `adapters/deepseek-harness/acceptance.md` records
that six skills passed user-level discovery and explicit loading,
with natural-language auto-trigger passing for three of them.
All of these are historical, platform-specific, and — for automatic
triggering and cross-session behaviour — mostly recorded as
**unverified** in `registry/compatibility-matrix.csv`. Treat them
as "what was observed then, there", not as "what will happen now,
here".

## Suite 4 — Compatibility matrix (manual review, not a test run)

**What it checks:** for each deployment, five separate columns —
installation, discovery, execution, automatic trigger, cross-session
— and the evidence file for each.

**Files:** `registry/compatibility-matrix.csv`,
`tests/compatibility/README.md`.

**Procedure:**

1. Read one row of the matrix.
2. For each of the five columns, note whether the cell says
   "verified", "unverified", "not verified", "pending", or gives a
   specific historical observation — and the date / evidence file
   it cites.
3. Do **not** upgrade a cell from "unverified" to "verified" on the
   basis of reading it. Only a new, recorded run (Suite 3, on that
   platform, in a new session) can do that, and the run must be
   recorded with its date and evidence.

**Known limits already in the matrix (read them before you test):**
ChatGPT skills were installed at source-freeze time and were not
re-deployed from this repository; independent ordinary-chat discovery
is unverified for all 14. Codex Superpowers were found only in a
temporary local directory (14 items) and 0 items in the default
directory; native auto-loading is unverified. Muse cross-session
behaviour is unverified for all eight skills. DeepSeek Harness has
no independent cross-session acceptance record.

## Suite 5 — Licence and privacy re-check (manual, before any release)

**What it checks:** that nothing in the release has a licence or
privacy problem that the scripted suites cannot see.

**Procedure (manual):**

1. For every skill you intend to include in a release, confirm its
   licence from `registry/upstream-sources.csv` and
   `registry/deployments.csv`, and that a licence file is present
   where the registry says one is (see the audit summary — as of
   2026-12-17 the nine original core skills are MIT, each with its
   own LICENSE file; `writing-skills` is licence-pending).
2. Search the release tree for credentials, session files, and
   personal data, using the same categories as the audit (email,
   phone, national ID, API keys / tokens, private keys, local
   absolute paths, real names beyond the owner and upstream authors).
   The audit found no real credentials and no real personal email
   or phone number; the only email-like strings are synthetic
   `example.com` test fixtures in upstream test patterns, and the
   only key-like string is a literal `"production-key"` placeholder
   in the same upstream fixture. Re-run that search before any
   release — do not rely on this audit's date.
3. Confirm the three frozen ZIPs are **not** in the release tree
   (only their hash manifests in `archives/manifests/` are), and
   that `writing-skills` body text and `presentation-design`
   original files are still local-only, as recorded.

**Pass criterion:** no unresolved licence gap and no private
material in the release tree. If either is found, the release is
blocked until it is fixed — see `RELEASE_NOTES_v1.0.1.md`.

## Suite 6 — MarkItDown tool acceptance (Codex tool, not a skill)

**What it is:** a document-conversion tool kept under
`adapters/codex/tools/markitdown/`, with a lock file and a synthetic
acceptance script. It is **not** one of the 27 skills.

**Historical record (from `adapters/codex/acceptance.md`, not from
this audit):** install version and `pip check` exited 0; nine
assertions on self-made real-format samples exited 0; five file
formats and Chinese UTF-8 met their assertions; a scanned PDF with
no OCR produced empty output, recorded as a capability boundary,
not a failure. No extrapolation is made to complex layouts,
uncached formulas, or faithful chart recovery.

**Procedure if you re-check it:** follow
`adapters/codex/tools/markitdown/README.md` in your own environment,
with synthetic samples only. This audit did **not** run it, install
its dependencies, or check its lock file against a live package index.

## Reporting a test run

For each suite, record in one place (an issue, or a dated note in
the release preparation folder):

- Suite, date, environment (OS, Python version if relevant, agent
  platform and session type), commands run (exact text), exit codes,
  pass / fail / skipped per case, and any output you relied on.
- Anything you did **not** run, and why.
- Anything that differs from the historical record, with the
  historical date cited.

A test report that only says "all tests passed" without the
per-case list above is not a test report for this repository.
