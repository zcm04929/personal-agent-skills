# Migration — one complete cross-platform example

> Status: documentation only, based on files already in this
> repository. No code was run while drafting this guide, and no skill
> was re-installed or re-tested as part of drafting it.
>
> File name decided 2026-12-17: this guide is published as
> `docs/MIGRATION-EXAMPLE.md`. The existing `docs/migration.md`
> (migration baseline: frozen-ZIP recovery and the DeepSeek Harness
> fixed-commit restore) is **not** replaced or deleted.

## The example

- **Skill:** `verification-before-completion`
- **Source platform:** ChatGPT (canonical core text in this registry)
- **Target platform:** Muse
- **Why this pair:** both forms already exist in this repository, so
  every difference below can be checked against a real file instead
  of being invented. The ChatGPT form is the canonical core text;
  the Muse form is the frozen Muse adaptation (Adaptation 1.1.0,
  verified at freeze in a new ordinary Muse session for discovery,
  reading, and execution — see `adapters/muse/README.md`).

Do not use this example as proof that *any* skill migrates the same
way. The changes below are specific to this skill and these two
platforms.

## Before — source (ChatGPT / core)

Location in this repository:

```text
core/skills/verification-before-completion/
├── LICENSE                  # MIT, Copyright (c) 2025 Jesse Vincent
├── SKILL.md                 # 42 lines; starts with YAML frontmatter
└── references/
    └── tests.md             # V1–V4 acceptance cases
```

Key properties of the source file (`core/skills/verification-before-completion/SKILL.md`):

- Starts with a YAML frontmatter block:
  `name: verification-before-completion` and a `description:` field,
  followed by a blank line, then the body.
- Folder and skill name use **hyphens**: `verification-before-completion`.
- No `skill.yaml` file. ChatGPT-side metadata lives separately in
  `adapters/chatgpt/skills/verification-before-completion/agents/openai.yaml`.
- Upstream: obra/superpowers v7.0.2, revision
  `22f0b463e7a5e579904dd6211a520321035526f7`, source blob
  `7d45333cc4a49c57a80df6c1fe2fa777a207afbc`.
- Recorded SHA-256 in `registry/skills.csv`:
  `ba79997f3113b19b95aa50be3b0dbdd004abd402712372bf60ba3ff9891c087f`
  (this hash is for the core file *with* frontmatter).

## After — target (Muse)

Location in this repository:

```text
adapters/muse/skills/verification_before_completion/
├── LICENSE                  # MIT, Copyright (c) 2025 Jesse Vincent (same licence)
├── SKILL.md                 # Same body, frontmatter removed
├── references/
│   └── tests.md
└── skill.yaml               # Muse metadata (5 fields)
```

The Muse `skill.yaml` (read from the repository file) records:

```yaml
name: "verification_before_completion"
title: "Verification Before Completion"
description: "核查实质性交付的当前版本与证据，用于准备交付、提交或宣布文档已修订、代码已修复、测试通过、实验或数据结论成立时；日常聊天和普通理论教学不启用。"
category: "Work and knowledge"
include_in_prompt: true
```

## What changes

| Item | Source (ChatGPT / core) | Target (Muse) | Why |
| --- | --- | --- | --- |
| Folder name | `verification-before-completion` | `verification_before_completion` | Muse uses snake_case folder names, matching `skill.yaml` |
| Skill `name:` | `verification-before-completion` (frontmatter) | `verification_before_completion` (`skill.yaml`) | Same reason; the name is how the agent finds the skill |
| Frontmatter | YAML block at the top of `SKILL.md`, then a blank line | **Removed** — `SKILL.md` starts directly with the body | Muse `SKILL.md` files in this repository carry no frontmatter |
| Metadata file | `agents/openai.yaml` (ChatGPT side, in `adapters/chatgpt/`) | `skill.yaml` (in the skill folder itself) | Each platform stores its metadata in its own place and format |
| `include_in_prompt` | Not a Muse concept in the core file; ChatGPT metadata records its own invocation setting | `true` | This is the **only** skill in the Muse set with `include_in_prompt: true`, so it appears in a new session's initial list. The other seven Muse skills are `false` (discoverable by search, not listed up front) |
| File hash | Recorded hash for the core file (see above) | Different hash, recorded in `registry/deployments.csv` for the Muse deployment | Removing the frontmatter changes the bytes, so the hash *must* change. A matching hash after this edit would be a red flag, not a success |

## What stays the same

- **The body text** of `SKILL.md` — the verification gate (define the
  claim → perform the check → read the evidence → compare and report),
  the per-deliverable check table, and the four reporting states
  (Verified complete / Partially complete / Unverified / Blocked by
  permissions) — is byte-for-byte the core body after the frontmatter
  and its following blank line are removed. This is stated in
  `adapters/muse/README.md` and is the property the frozen ZIP's
  hash manifest was checked against.
- **The licence** — MIT, Copyright © 2025 Jesse Vincent, in both
  folders. The licence file is copied, not rewritten.
- **`references/tests.md`** — the V1–V4 acceptance cases travel
  unchanged with the skill.
- **The upstream attribution** — obra/superpowers v7.0.2, revision
  `22f0b463…`, is recorded for both forms in
  `registry/upstream-sources.csv`.

## How to do the migration yourself (file operations only)

```sh
# 1. Start from a fresh copy of the repository (do not edit the registry in place).
cp -r core/skills/verification-before-completion /tmp/vbc-muse/

# 2. Rename the folder to snake_case.
mv /tmp/vbc-muse/verification-before-completion /tmp/vbc-muse/verification_before_completion

# 3. Remove the YAML frontmatter block and the blank line that follows it
#    from the top of SKILL.md. Do not edit any other line.
#    (Do this in a text editor; the result must start with the body heading.)

# 4. Add skill.yaml in the skill folder, with the five fields shown above
#    (name, title, description, category, include_in_prompt: true).
#    Copy the description exactly as recorded in the existing Muse file;
#    do not paraphrase it.

# 5. Keep LICENSE and references/tests.md exactly as they are.
```

Then copy the finished folder into your Muse skills directory
(`~/workspace/custom-skills/` in the frozen record) and follow the
discovery check in [`QUICKSTART.md`](QUICKSTART.md) Step 3.

**Do not** do the migration by retyping the skill from memory, and
**do not** "improve" the body text during migration. A migration is a
format change, not a rewrite. If you want to change the workflow
itself, do that as a separate, recorded change to the canonical core
text first, then migrate again.

## How to verify the migrated skill is found

1. Start a **new** ordinary Muse session.
2. Ask Muse to find the skill by name: `verification_before_completion`.
   Because `include_in_prompt` is `true`, it should also appear in the
   new session's initial skill list — this is the one skill in the set
   for which that is expected.
3. Ask it to read the skill back, and to run acceptance case V1 from
   `references/tests.md` (see [`QUICKSTART.md`](QUICKSTART.md) Step 4).
4. Record: found by name (yes/no), listed up front (yes/no), V1
   pass/fail, and the session date. Cross-session behaviour and
   automatic triggering are **unverified** for this skill in the
   compatibility matrix — a pass in one new session does not prove
   either of those.

If the skill is not found, check folder name, `skill.yaml` name
matching the folder, and that you started a new session — in that
order — before editing the skill text.

## The same skill on the other two deployed platforms (summary only)

| Platform | Form in this repository | What is different from core |
| --- | --- | --- |
| ChatGPT | `core/skills/verification-before-completion/` + `adapters/chatgpt/skills/verification-before-completion/agents/openai.yaml` | Core text as-is, with frontmatter; OpenAI metadata kept beside it, not inside the skill folder |
| Codex | `upstream/superpowers/6.3.0-openai-curated-981b02c0/skills/verification-before-completion/` | **Different upstream lineage** (Superpowers 6.3.0 curated snapshot, not v7.0.2). Do not treat it as a migrated copy of the core text; it is a separate upstream entry that happens to share the name |
| DeepSeek Harness | `core/skills/verification-before-completion/` copied as-is to `%USERPROFILE%\.dsh\skills\` | No rename, no frontmatter removal; file hashes recorded in `adapters/deepseek-harness/hashes.md` |

## What this guide does not cover

- Migrating a skill **to** a Reserved / Not Deployed platform
  (Gemini, Gemini CLI, Antigravity, Claude, Claude Code, DeepSeek,
  Doubao, WorkBuddy). Those directories contain only a "Reserved /
  Not Deployed" note in v1.0.0; there is no tested target format in
  this repository to migrate to.
- Migrating the nine original core skills: as of 2026-12-17 they are
  licensed under MIT (Copyright (c) 2026 Hernández Zhao), so the
  permission question is settled — the *mechanics* are the same as
  for any other skill. Check the skill's own LICENSE file before
  copying, as with any skill.
- Migrating `presentation-design` (AGPL-3.0, original files local
  only) or `writing-skills` (licence pending, body local only).
  Neither is distributed from this repository in v1.0.0.
