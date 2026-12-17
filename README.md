# Personal Agent Skills Registry

> **Read this first — licensing status (2026-12-17, updated after the owner's decision).**
> The repository root carries an MIT License (Copyright © 2026 Hernández Zhao).
> On 2026-12-17 the owner re-licensed the nine original core skills in
> `core/skills/` under the same MIT License (Copyright © 2026 Hernández Zhao);
> each of those nine folders now carries its own LICENSE file, and its SKILL.md
> states the MIT licence. The nine skills are version 1.0.1 (licence-only
> change from 1.0.0, 2026-12-17; no functional change). Four adapted skills carry their own MIT / Apache-2.0
> licences (see [Third-party attribution](#third-party-attribution-and-licences) below).
> `presentation-design` (AGPL-3.0, distribution terms not settled) and
> `writing-skills` (licence pending) remain metadata-only and are **not**
> covered by MIT.

## What this is — in one minute

An **agent skill** is a short, written playbook that tells an AI agent how to
do one kind of work well: what to read first, what checks to run, what a good
result looks like, and what not to invent. Different AI platforms store those
playbooks in different folders and formats, so the same playbook often has to
be copied and reshaped for each platform.

This repository is a **registry for one person's agent skills, kept so the
same skill can be found, checked, and reused on more than one platform**.
It contains:

- **27 named skills** (see the table below) — short work instructions for
  research, writing, code review, debugging, exam preparation, and checking
  a deliverable before calling it done.
- **One canonical copy of each skill** in `core/skills/`, plus the
  platform-specific copy that was actually installed, in `adapters/`.
- **A registry** (`registry/*.csv`) that records, for every skill, its
  source, version, fixed upstream revision where applicable, file hash,
  licence, and which platforms it was deployed to.
- **Upstream sources kept with their own licences** in `upstream/`, so you
  can tell what was written here from what was adapted from someone else.
- **Tests and verification tools** in `tests/` and `tools/` that check the
  registry itself — file presence, hashes, and references — rather than
  claiming the skills were re-run on every platform.

## Who it is for

- **You, if you use more than one AI agent** (for example ChatGPT, Codex,
  Muse, or a DeepSeek harness) and want the same working habits — "check
  the evidence before you say it is done", "reproduce one bug at a time",
  "separate what you read from what you inferred" — available on each of
  them without rewriting the playbook from scratch.
- **You, if you maintain skills for yourself** and want a record of where
  each one came from, which version is frozen, and what has and has not
  been verified on each platform.
- **Not** a plug-and-play skill store, and **not** a tutorial for any exam
  or subject. The exam-preparation skills in this repository are written
  for one person's study plan; they are examples of the format, not a
  course.

## Try it in under 5 minutes

No account, paid service, or installation script is needed to read the
repository. To try one skill:

```sh
git clone https://github.com/zcm04929/personal-agent-skills.git
cd personal-agent-skills
ls core/skills/verification-before-completion/
```

That folder is the worked example in [`docs/QUICKSTART.md`](docs/QUICKSTART.md):
copy it into your own agent's skills directory (the exact destination
depends on your platform — the Quick Start lists the four platforms this
repository has actually deployed to), then ask your agent to use it the
next time you hand it a document, a code fix, or a test result and ask
whether it is really finished. The skill's own acceptance cases are in
`core/skills/verification-before-completion/references/tests.md`.

If you only want to read, start with [`docs/QUICKSTART.md`](docs/QUICKSTART.md),
then [`docs/MIGRATION-EXAMPLE.md`](docs/MIGRATION-EXAMPLE.md) for how a skill moves from
one platform to another, and [`docs/TESTING.md`](docs/TESTING.md) for what
was and was not verified.

## Repository structure

```text
personal-agent-skills/
├── README.md                 # This file
├── LICENSE                   # MIT, Copyright (c) 2026 Hernández Zhao (root; the nine original core skills carry the same MIT licence in their own folders — see licensing note above)
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── core/skills/              # 13 canonical skill texts (27 skills are registered in total;
│                             # the other 14 are upstream skills registered from upstream/)
├── adapters/                 # 12 platform directories; 4 with historical deployments,
│                             # 8 reserved / not deployed
│   ├── chatgpt/              # 14 historical deployments, 13 retained entry points
│   ├── codex/                # 18 historical deployments
│   ├── muse/                 # 8 historical deployments
│   ├── deepseek-harness/     # 6 historical deployments
│   └── gemini/ gemini-cli/ antigravity/ claude/ claude-code/
│       deepseek/ doubao/ workbuddy/   # Reserved / Not Deployed
├── upstream/                 # Third-party material, kept with its own licence
│   ├── superpowers/          # obra/superpowers, Codex curated 6.3.0 (partial snapshot, 58/73 files)
│   ├── anthropics-skills/    # anthropics/skills, pptx only (Apache-2.0)
│   ├── wshobson-agents/      # wshobson/agents, python-testing-patterns only (MIT)
│   ├── baoyu-skills/         # Source record only; original files not in this snapshot
│   └── guizang-ppt-skill/    # Source record only; original files not in this snapshot
├── registry/                 # skills.csv, deployments.csv, platforms.csv,
│                             # compatibility-matrix.csv, upstream-sources.csv,
│                             # github-candidates.csv, open-items.md
├── tests/                    # Behavioural, compatibility and integrity notes;
│                             # one synthetic fixture (sequence-gap)
├── tools/                    # verify_registry.py, verify_archive.py (registry checks only)
├── docs/                     # architecture.md, maintenance.md, migration.md,
│                             # security-policy.md, source-review.md
└── archives/manifests/       # Hash manifests for the three frozen ZIPs, which
                              # themselves stay local and are NOT in this repository
```

Counts in this README are taken from `registry/*.csv` as of the 2026-12-17
snapshot: 27 registered skills, 46 deployment records, 12 platform
directories, 225 files in the repository (excluding `.git`) — 240 files
after Commit 1 + Commit 2 add 9 LICENSE files and 6 new documents
(QUICKSTART, MIGRATION-EXAMPLE, TESTING, ROADMAP, 2 issue templates).

## Skills

One line per registered skill. "Core" means the canonical text is in
`core/skills/`; "Upstream" means the text is registered from `upstream/`.
Licence is the licence recorded for that skill. After the owner's
2026-12-17 decision, the nine original core skills are MIT
(Hernández Zhao, 2026), each with its own LICENSE file.
`presentation-design` and `writing-skills` remain exceptions (see table).

| Skill | Kind | Purpose | Licence (as recorded) |
| --- | --- | --- | --- |
| `academic-defense` | Core | Organise a thesis / project defence: evidence, slides, talk, Q&A. | MIT (Hernández Zhao, 2026) |
| `academic-literature-review` | Core | Search, read, and extract evidence from academic literature. | MIT (Hernández Zhao, 2026) |
| `baoyu-infographic` | Core, adapted | Choose structure and style for infographics and technical diagrams. | MIT (Jim Liu, 2026) |
| `brainstorming` | Upstream, Codex | Structured brainstorming workflow. | MIT (obra/superpowers) |
| `dispatching-parallel-agents` | Upstream, Codex | Split work across parallel sub-agents. | MIT (obra/superpowers) |
| `english1-analysis` | Core | Close reading and error analysis for English exam preparation. | MIT (Hernández Zhao, 2026) |
| `executing-plans` | Upstream, Codex | Execute a written plan step by step. | MIT (obra/superpowers) |
| `experiment-validation` | Core | Design controlled experiments and check whether data claims hold. | MIT (Hernández Zhao, 2026) |
| `finishing-a-development-branch` | Upstream, Codex | Finish, review, and merge a development branch. | MIT (obra/superpowers) |
| `npee-math1-tutor` | Core | Tutoring for a postgraduate mathematics exam (concepts, proofs, drills). | MIT (Hernández Zhao, 2026) |
| `npee-politics-tutor` | Core | Tutoring for a postgraduate politics exam (concepts, examples, self-checks). | MIT (Hernández Zhao, 2026) |
| `performance-evaluation` | Core | Review study progress against evidence: first attempts, retests, transfer. | MIT (Hernández Zhao, 2026) |
| `pptx` | Core, adapted | Produce and check editable PowerPoint / PPTX files. | Apache-2.0 (Anthropic) |
| `presentation-design` | Core, adapted — metadata only | Presentation layout adapted from an upstream HTML-demo skill. Original files stay local; distribution terms not settled. | AGPL-3.0 (upstream record) — **do not treat as MIT** |
| `python-testing-patterns` | Upstream, Codex | Python testing patterns (single skill taken from a larger host). | MIT (wshobson/agents) |
| `receiving-code-review` | Upstream, Codex | Receive and act on a code review. | MIT (obra/superpowers) |
| `requesting-code-review` | Upstream, Codex | Request a code review. | MIT (obra/superpowers) |
| `scut-811-tutor` | Core | Tutoring for a signals-and-systems exam (concepts, derivations, drills). | MIT (Hernández Zhao, 2026) |
| `subagent-driven-development` | Upstream, Codex | Drive development through sub-agents. | MIT (obra/superpowers) |
| `systematic-debugging` | Core, adapted | Reproduce a fault, test one hypothesis at a time, then regress. | MIT (Jesse Vincent, 2025) |
| `test-driven-development` | Upstream, Codex | Test-driven development workflow. | MIT (obra/superpowers) |
| `using-git-worktrees` | Upstream, Codex | Work with Git worktrees. | MIT (obra/superpowers) |
| `using-superpowers` | Upstream, Codex | How to use the Superpowers skill set. | MIT (obra/superpowers) |
| `verification-before-completion` | Core, adapted | **Check the current version and its evidence before calling a deliverable done.** The recommended first skill to try. | MIT (Jesse Vincent, 2025) |
| `weekly-research-report` | Core | Write a weekly research / project report from evidence, not from plans. | MIT (Hernández Zhao, 2026) |
| `writing-plans` | Upstream, Codex | Write a plan before implementing. | MIT (obra/superpowers) |
| `writing-skills` | Upstream, Codex — metadata only | Writing skills; external-document reuse licence pending. Body stays local. | **Licence pending — not distributed** |

Platforms actually deployed to (historical, from `registry/platforms.csv`):
ChatGPT (14), Codex (18), Muse (8), DeepSeek Harness (6).
Reserved / not deployed: Gemini, Gemini CLI, Antigravity, Claude,
Claude Code, DeepSeek, Doubao (豆包), WorkBuddy. A reserved directory
means "no skill, no install, no acceptance record in v1.0.2" — not a
promise that it works there.

## Installation / copying a skill

There is no installer. A skill is a folder containing a `SKILL.md` file
(and, on some platforms, a small metadata file such as `skill.yaml` or
`agents/openai.yaml`). To use one:

1. Clone this repository (see "Try it" above).
2. Pick a skill from the table above and read its `SKILL.md` first.
3. Copy that skill's folder into your agent platform's skills directory.
   The exact destination and any renaming are platform-specific — see
   [`docs/QUICKSTART.md`](docs/QUICKSTART.md) for the worked example and
   [`docs/MIGRATION-EXAMPLE.md`](docs/MIGRATION-EXAMPLE.md) for what changes between
   platforms.
4. Start a new agent session and ask the agent to list / find the skill
   by name. If it cannot find it, check the folder name and the metadata
   file for that platform before assuming the skill itself is broken.

Do not copy the whole repository into an agent's skills directory.
`core/skills/` is a registry, not an install directory, and the repository
itself is deliberately kept outside any agent's automatic discovery path.

## Testing and verification

See [`docs/TESTING.md`](docs/TESTING.md) for the full process. In short:

- **Registry integrity** — `tools/verify_registry.py` checks that every
  skill, deployment, and hash recorded in `registry/*.csv` points at a
  file that exists, with the recorded hash and required metadata.
  This is a check of the *registry*, not a re-run of the skills.
- **Synthetic fixture** — `tests/fixtures/sequence-gap/` is a small,
  self-contained exercise (find missing IDs in an integer sequence)
  used to check a data-integrity idea without real experiment data.
- **Behavioural checks** — each skill's `references/tests.md` lists
  independent test cases to run by hand in a new agent session.
- **What was re-run, and what was not, in this release preparation:**
  on 2026-12-17, Suite 1 passed on the release head, and the Quick
  Start V1–V4 for `verification-before-completion` was run in a new
  session on each of four platforms: discovery + V1–V4 all passed on
  Muse, DeepSeek Harness and Codex; on ChatGPT web, discovery failed
  (the installed skill file was not read), V1 behaviour was correct
  but attribution to the installed skill is unconfirmed, and V4 passed.
  The other skills were not re-installed, re-executed, or re-tested;
  their historical acceptance records (dated 2026-12-07) are cited in
  `adapters/*/acceptance.md` and `registry/compatibility-matrix.csv`,
  with their limits stated there (for example, automatic triggering
  and cross-session behaviour are unverified for most skills). Do not
  read "verified at freeze" as "verified today on your machine".

## Third-party attribution and licences

| Source | What is kept here | Licence |
| --- | --- | --- |
| [obra/superpowers](https://github.com/obra/superpowers) | `verification-before-completion` and `systematic-debugging` adaptations in `core/skills/`; 14 Codex skills in `upstream/superpowers/6.3.0-openai-curated-981b02c0/` (partial snapshot, 58 of 73 manifest files) | MIT, Copyright © 2025 Jesse Vincent |
| [anthropics/skills](https://github.com/anthropics/skills) | `pptx` adaptation in `core/skills/pptx/`; original entry + licence in `upstream/anthropics-skills/` | Apache-2.0 |
| [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | `baoyu-infographic` adaptation in `core/skills/` | MIT, Copyright © 2026 Jim Liu |
| [wshobson/agents](https://github.com/wshobson/agents) | `python-testing-patterns` only, in `upstream/wshobson-agents/` | MIT, Copyright © 2024 Seth Hobson |
| [op7418/guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill) | `presentation-design` — metadata and adaptation notes only; original files stay local | AGPL-3.0 (upstream record); distribution terms not settled — **not** redistributed as MIT |

The three frozen ZIPs (`ChatGPT-Agent-Skills-V2.0-Frozen.zip`,
`Codex-Agent-Skills-V1.0-Frozen.zip`, `Muse-Agent-Skills-V1.0-Frozen.zip`)
are **not** in this repository. Only their hash manifests are kept, in
`archives/manifests/`.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). In short: propose a skill or a
fix by opening an issue first, record its source and licence before
adding any text, and do not submit material you do not have the right
to share. New scripts, hooks, MCP servers, and dependencies need a
separate review — adding a text skill does not authorise running code.

## What this is NOT

- Not a skill store, not a marketplace, and not a promise that any skill
  works on your platform, in your language, or for your subject.
- Not a course, textbook, or exam syllabus. The exam skills are one
  person's study tools.
- Not a claim of users, stars, downloads, or adoption. This repository
  was made public on 2026-12-17; no usage numbers are claimed anywhere
  in it.
- Not a substitute for the upstream projects. If you want the full
  Superpowers set, the full Anthropic skills, or the full wshobson
  agents collection, go to those projects directly.

## Security

See [`SECURITY.md`](SECURITY.md) and [`docs/security-policy.md`](docs/security-policy.md).
Report a security problem or suspected private material privately to the
repository owner. Do not open a public issue containing credentials,
session data, or personal information. This repository should contain
no credentials, session files, or original experiment data; if you find
any, report it rather than copying it elsewhere.

---

## 中文版

> **先读许可说明（2026-12-17，所有者已决定）。**
> 仓库根目录是 MIT 许可证（Copyright © 2026 Hernández Zhao）。2026-12-17，
> 所有者已把 `core/skills/` 里的九项原创技能也按同一 MIT 许可证重新许可
> （Copyright © 2026 Hernández Zhao），每项目录下附 LICENSE 文件，正文
> 亦写明 MIT 许可。九项技能中八项版本号为 1.0.2（2026-12-17 泛化个人考研/毕设背景，工作流程无功能变化）；npee-politics-tutor 仍为 1.0.1（2026-12-17 仅改许可证）。四项改编技能各有自己的 MIT / Apache-2.0 许可证
> （见下文“第三方来源与许可”）。`presentation-design`（AGPL-3.0，分发
> 条件未定）与 `writing-skills`（许可待定）仍仅保留元数据，不在 MIT
> 覆盖范围内。

### 这是什么——一分钟看懂

**Agent skill（智能体技能）** 是一份简短的书面工作法：告诉 AI
智能体做一类工作时先读什么、做哪些核查、什么样的结果算好、什么
不能编造。不同 AI 平台存放这些工作法的文件夹和格式不一样，所以
同一份工作法常常要在每个平台上复制、改写一次。

这个仓库是**一个人用的 Agent 技能注册表**，目的是让同一份技能
能在多个平台上被找到、被核查、被复用。它包含：

- **27 项已登记技能**（见上表）——研究、写作、代码评审、调试、
  备考、交付前核查等工作的短篇工作法；
- 每项技能在 `core/skills/` 里有一份**规范正文**，在 `adapters/`
  里有实际安装过的**平台版本**；
- `registry/*.csv` 登记每项技能的来源、版本、上游固定版本、文件
  哈希、许可证和部署过的平台；
- `upstream/` 按原许可证保留第三方材料，分得清哪些是自己写的、
  哪些是改编别人的；
- `tests/` 和 `tools/` 核查注册表本身——文件在不在、哈希对不对、
  引用全不全——而不是声称每项技能都在每个平台上重新跑过。

### 适合谁

- 在多个 AI 平台（例如 ChatGPT、Codex、Muse、DeepSeek Harness）
  之间切换，希望同一套工作习惯——“说完成之前先核对证据”、
  “一次只验证一个假设”、“读到的和推断的分开写”——在每个平台
  上都能用，而不想每次从头重写的人；
- 自己维护技能、想留一份来源、冻结版本和各平台验证情况记录的人。
- **不是**即插即用的技能商店，也**不是**任何考试或学科的教程。
  仓库里的备考技能是为一个人的学习计划写的，是格式示例，不是课程。

### 五分钟试用

读仓库不需要账号、付费或安装脚本。试一项技能：

```sh
git clone https://github.com/zcm04929/personal-agent-skills.git
cd personal-agent-skills
ls core/skills/verification-before-completion/
```

这个文件夹就是 [`docs/QUICKSTART.md`](docs/QUICKSTART.md) 里的工作示例：
把它复制到你自己智能体的技能目录（具体位置因平台而异，Quick Start
里列了本仓库实际部署过的四个平台），然后在下一次把文档、代码修复
或测试结果交给智能体、问它“是不是真的完成了”的时候让它用这项技能。
它自己的验收用例在
`core/skills/verification-before-completion/references/tests.md`。

只想先读一读的话，从 [`docs/QUICKSTART.md`](docs/QUICKSTART.md) 开始，
再看 [`docs/MIGRATION-EXAMPLE.md`](docs/MIGRATION-EXAMPLE.md)（技能怎么跨平台迁移）
和 [`docs/TESTING.md`](docs/TESTING.md)（验证过什么、没验证过什么）。

### 仓库结构、技能表、安装、测试、第三方许可、贡献、安全

与上文英文版一致，以英文版为准；中文版只做阅读方便，不另作
承诺。结构、技能表、许可表和“这不是什么”四节请以英文版表格
为准，避免两版口径漂移。

### 这不是什么

- 不是技能商店、不是市场，也不承诺任何技能在你的平台、语言或
  学科上一定能用。
- 不是课程、教材或考试大纲。备考技能是一个人的学习工具。
- 不声称有用户、星标、下载量或采用情况。本仓库 2026-12-17 才
  公开，仓库内不声称任何使用数据。
- 不能替代上游项目。想要完整的 Superpowers、Anthropic skills
  或 wshobson agents，请直接去上游项目。
