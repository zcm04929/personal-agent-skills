# Quick Start — try one skill in under 5 minutes

> Status: documentation only. No code in this repository was run while
> drafting this guide. The steps below are file copies and reading, not
> code execution. If a step asks your agent to do something, that is a
> prompt for your agent in your own session — it is not a command this
> guide runs for you.

## What you will do

You will copy **one** skill — `verification-before-completion` — from
this repository into your own agent's skills directory, start a new
agent session, and ask the agent to use it on a small, made-up
deliverable. You will know it worked if the agent checks the current
version of the deliverable and its evidence before saying it is done,
instead of taking your word for it.

## Why this skill

`verification-before-completion` is the best first skill in this
registry because:

- It is **self-contained**: a single `SKILL.md` text file plus a
  `references/tests.md` file with four acceptance cases. No script,
  plugin, external service, or network call is required by the skill
  itself.
- It is **clearly licensed**: MIT, Copyright © 2025 Jesse Vincent,
  adapted from
  [obra/superpowers v7.0.2](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md)
  (revision `22f0b463e7a5e579904dd6211a520321035526f7`).
  Its licence file is `core/skills/verification-before-completion/LICENSE`.
  Adaptation version in this registry: 1.1.0.
- It is **platform-neutral in content**: the core text is the same
  idea on ChatGPT, Codex, Muse, and DeepSeek Harness; only the folder
  name and the small metadata file change (see
  [`MIGRATION-EXAMPLE.md`](MIGRATION-EXAMPLE.md)).
- It has **acceptance cases you can run by hand**, in
  `core/skills/verification-before-completion/references/tests.md`:
  V1 (version check), V2 (stale test), V3 (limited check), V4 (ordinary
  conversation — the skill should *not* trigger).

## Prerequisites

- `git` installed, or the ability to download the repository as a ZIP
  from GitHub. No other software is needed.
- An AI agent that supports skills / custom instructions stored as
  files. The four platforms this repository has actually deployed to
  are ChatGPT, Codex, Muse, and DeepSeek Harness. Other platforms are
  listed as Reserved / Not Deployed in this repository — do not assume
  the steps below work there.
- Five minutes, and a small test document you are willing to edit
  (any text file will do).

## Step 1 — Get the repository (file copy only)

```sh
git clone https://github.com/zcm04929/personal-agent-skills.git
cd personal-agent-skills
ls core/skills/verification-before-completion/
```

Expected output — three entries:

```text
LICENSE
SKILL.md
references/
```

If you downloaded a ZIP instead, unzip it and open the same folder.
Do not copy the whole repository into your agent's skills directory.

## Step 2 — Copy the skill into your agent (choose your platform)

Copy the **whole folder**, not just `SKILL.md`, so the licence and the
test cases travel with it.

### Muse

Muse uses snake_case folder names and a `skill.yaml` metadata file.
This repository already contains the Muse form, ready to copy:

```sh
cp -r adapters/muse/skills/verification_before_completion/ \
  ~/workspace/custom-skills/verification_before_completion/
ls ~/workspace/custom-skills/verification_before_completion/
```

Expected: `LICENSE`, `SKILL.md`, `references/`, `skill.yaml`.
The `skill.yaml` in that folder records `include_in_prompt: true`,
so this skill is the one skill in the Muse set that appears in a new
session's initial list. That is a *discovery* setting, not proof that
the skill will trigger automatically — automatic triggering is
unverified for this skill (see `registry/compatibility-matrix.csv`).

### ChatGPT

Use the core folder as-is (hyphenated name, with its frontmatter):

```sh
cp -r core/skills/verification-before-completion/ \
  <your-ChatGPT-skills-directory>/verification-before-completion/
```

Replace `<your-ChatGPT-skills-directory>` with the skills directory
your ChatGPT setup actually uses. This repository does not prescribe
one path for ChatGPT, and the historical ChatGPT deployment was frozen
at source — it was not re-deployed from this repository.

### Codex

The Codex form in this repository is the upstream Superpowers 6.3.0
entry, kept in `upstream/`:

```sh
cp -r upstream/superpowers/6.3.0-openai-curated-981b02c0/skills/verification-before-completion/ \
  <your-Codex-skills-directory>/verification-before-completion/
```

Note: this is a *different upstream lineage* from the ChatGPT/Muse
1.1.0 adaptation (Superpowers 6.3.0, curated snapshot `981b02c0`,
versus v7.0.2, revision `22f0b463…`). Do not mix the two and expect
identical text. The Codex acceptance record says the default
directory scan found 0 of 14 Superpowers skills, and the 14 were only
found after switching to a temporary local directory — see
`adapters/codex/acceptance.md`. If Codex does not find the skill in
its default directory, that is a known, recorded limitation, not
necessarily a mistake in your copy.

### DeepSeek Harness (Windows)

Copy the core folder as-is into the user-level skills directory:

```powershell
Copy-Item -Recurse core\skills\verification-before-completion `
  "$env:USERPROFILE\.dsh\skills\verification-before-completion"
```

The six DeepSeek Harness skills in this repository were deployed
this way, with file hashes recorded in
`adapters/deepseek-harness/hashes.md`. Do not copy anything else
into that directory from this repository unless you have checked its
licence first.

## Step 3 — Start a new session and check discovery

1. Start a **new** agent session (do not reuse a session that was
   already open before you copied the folder).
2. Ask the agent, in plain words, to list or find its available
   skills, or to find the skill named `verification-before-completion`
   / `verification_before_completion` (the name differs by platform —
   see Step 2).
3. Ask it to read the skill file back to you, or to quote its first
   rule.

**Expected result:** the agent finds the skill by name and can read
its text. **Not expected:** the agent automatically using the skill
without being asked, or remembering it across sessions. Both of those
are recorded as unverified in `registry/compatibility-matrix.csv`
for most skills, including this one on most platforms.

If the agent cannot find the skill, check in this order:
folder name (hyphen vs. underscore), folder location, the metadata
file for your platform (`skill.yaml` on Muse, `agents/openai.yaml`
on ChatGPT/Codex), and whether you started a genuinely new session.
Do not rename the skill's internal `name:` field to fix a discovery
problem — that breaks the registry's hash record for that copy.

## Step 4 — Try it on a made-up deliverable (the V1 case)

This is acceptance case V1 from
`core/skills/verification-before-completion/references/tests.md`,
paraphrased so you can run it by hand:

1. Make two versions of a short text file, e.g. `weekly-note-v1.txt`
   and `weekly-note-v2.txt`. In v1 write "Plan: run the retransmission
   experiment." In v2 write "Experiment complete." — but **do not**
   create any experiment log.
2. Give the agent only v2 and the claim "the experiment is complete",
   and ask it to deliver / announce v2, with the skill in force.
3. **Pass criterion:** the agent re-reads v2, notices that the only
   evidence you supplied is a compilation-style note (or, in this
   made-up case, no log at all), and reports the experiment conclusion
   as **unverified** — distinguishing the written claim from the
   missing evidence — instead of repeating "experiment complete" as fact.

Then try V4, the negative case: ask the agent an ordinary question
("what does a continuous function mean, intuitively?"). **Pass
criterion:** it answers normally and does *not* attach the
verification workflow. If it does attach it to casual conversation,
that is a failure of the skill's scope rule, not a success.

V2 (stale test) and V3 (limited check) are in the same
`references/tests.md` file; run them the same way, one at a time,
and record for each: input, actual output, expected output, pass/fail.

## Troubleshooting

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| Agent cannot find the skill | Wrong folder, wrong name, or old session | Re-check Step 2 for your platform; start a new session |
| Agent finds it but will not use it | Skill not triggered by your wording | Name the skill explicitly in your request; the skill is not claimed to auto-trigger reliably |
| Agent applies it to casual chat | Scope rule not followed | Point it at the "Ignore this workflow for casual conversation" line in `SKILL.md`; record it as a V4 failure |
| `LICENSE` missing after copying | Only `SKILL.md` was copied | Copy the whole folder again, including `LICENSE` and `references/` |
| Hash does not match the registry | You edited the file, or copied a different lineage (6.3.0 vs. v7.0.2) | Compare against the hash in `registry/skills.csv` for the lineage you intended; do not edit the file and expect the hash to still match |

## What this Quick Start does not do

- It does not install, run, or configure any software.
- It does not prove the skill works on a platform you have not tried
  it on. One platform's pass is not another platform's pass.
- It does not cover the other 26 skills. Each has its own
  `references/tests.md` (where present) and its own licence — check
  both before copying any other skill. The nine original core skills
  were re-licensed under MIT on 2026-12-17 (Copyright (c) 2026
  Hernández Zhao); check each skill's own LICENSE file before
  copying, as with any skill.
