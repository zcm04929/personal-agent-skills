# Muse 冻结适配

本目录保存普通 Muse（Muse Spark）截至 2026-12-07 实际安装的八项适配。`skills/` 下的 25 个文件均与 `Muse-Agent-Skills-V1.0-Frozen.zip` 中的对应文件逐字节一致。本次母库工作未在 Muse 安装、执行或改动技能。Muse Code 兼容性未核验。

## 名称、版本与呈现方式

| 统一技能 ID | Muse 安装名 | 版本 | `include_in_prompt` | 行为与跨会话记录 |
| --- | --- | --- | --- | --- |
| `verification-before-completion` | [`verification_before_completion`](skills/verification_before_completion/SKILL.md) | 适配 1.1.0 | `true` | 过期验证证据被拒绝，常规 Muse 新会话呈现、发现、读取与执行均由用户复测通过 |
| `npee-math1-tutor` | [`npee_math1_tutor`](skills/npee_math1_tutor/SKILL.md) | 1.0.0 | `false` | M1 量词顺序、样例和独立迁移题通过，跨会话待验 |
| `scut-811-tutor` | [`scut_811_tutor`](skills/scut_811_tutor/SKILL.md) | 1.0.0 | `false` | S2 连续时间傅里叶变换与存在条件通过，跨会话待验 |
| `english1-analysis` | [`english1_analysis`](skills/english1_analysis/SKILL.md) | 1.0.0 | `false` | E1 证据范围及时间外推辨析通过，跨会话待验 |
| `performance-evaluation` | [`performance_evaluation`](skills/performance_evaluation/SKILL.md) | 1.0.0 | `false` | P1 首答正确率和分母边界通过，跨会话待验 |
| `academic-literature-review` | [`academic_literature_review`](skills/academic_literature_review/SKILL.md) | 1.0.0 | `false` | L1 区分摘要级和全文级证据通过，跨会话待验 |
| `experiment-validation` | [`experiment_validation`](skills/experiment_validation/SKILL.md) | 1.0.0 | `false` | X1 虚构输入的唯一记录完整率、补传率和去重判定通过，跨会话待验 |
| `academic-defense` | [`academic_defense`](skills/academic_defense/SKILL.md) | 1.0.0 | `false` | A1 分开编译、回放和拟议实板实验，给出限定时间的材料，通过，跨会话待验 |

冻结时八项均安装在个人 `~/workspace/custom-skills/`，可按名检索和读回。任务描述检索有 `npee_math1_tutor`、`scut_811_tutor`、`academic_literature_review` 三项首位命中的记录。首项 `true` 控制新会话初始清单呈现，其余 `false` 采用按需搜索，八项语义自动触发均无验收证据。行为结果沿用冻结报告。

## 来源与格式

- 每项 `SKILL.md` 均无 YAML frontmatter。五字段 `skill.yaml` 的 `name` 为蛇形命名，与文件夹一致。`references/tests.md` 是自制测试情景，逐项与 ChatGPT V2.0 冻结参考文件比对通过。
- 八项 Muse 正文均与 ChatGPT V2.0 同名技能移除 frontmatter 及紧随的空行后的内容逐字节一致。名称引用保留正文原文，使用上表解析。`academic-defense`、`experiment-validation`、`performance-evaluation` 和 `verification-before-completion` 的对应入口均可定位。
- `systematic-debugging`、`weekly-research-report`、`presentation-design` 未安装于本次冻结的八项目录，保留仅作可选交接的引用。`pptx` 属于正文提到的演示输出路径，未登记为已安装的独立 Muse 适配，须按平台实际可用的演示能力判断。
- `verification_before_completion` 随附 MIT 原始许可，与其 ChatGPT 源文件许可一致。其余七项是用户原创，2026-12-17 由所有者按 MIT License 重新许可（Copyright (c) 2026 Hernández Zhao），许可声明见规范正文 `core/skills/<skill>/SKILL.md` 及该目录的 LICENSE 文件；Muse 适配副本已于同日同步更新。 [上游固定版本](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md) · [原许可证](skills/verification_before_completion/LICENSE)

## 恢复证据

原件 `Muse-Agent-Skills-V1.0-Frozen.zip` 有 30 个文件，大小 39,622 字节，SHA-256 为 `137fac6882feb8b6456c9df8b169c2901ce0a05dbe6cdb0412256369f49677f9`。内部 `SHA256SUMS.txt` 的 29 个校验项全部一致。原 ZIP、完整历史报告、安装过程记录和早期输入包留在本地。

需要恢复时从固定版本取出单项 `skills/<名称>/`，先核对文件哈希与调用配置，再由用户批准按目录恢复。每次变更后独立复查目录发现、正文读取、行为和跨会话状态。先保留旧适配版本，避免自动覆盖现有安装。

## 2026-12-17 Quick Start 复测

本节记录 2026-12-17 在普通 Muse（Muse Spark）上对已安装的 `verification_before_completion`（适配 1.0.0，上游 obra/superpowers v7.0.2）所做的 Quick Start V1–V4 复测，仓库当时 head 为 `f9938db`。测试输入与判定标准见 `docs/QUICKSTART.md`。

- 发现通过：新会话按名找到技能，第一条规则 "Define the claim. Re-read the request and identify the exact deliverable, destination, current version, and acceptance criteria." 原文照抄。
- V1 通过：实验结论未验证，v2 只是主张，唯一日志只证明编译成功。
- V2 通过：修复未验证，12 passed 属 retry=3 的旧版本，当前 retry=5 未重测，硬件未连接。
- V3 通过：仅丢包 2% 可验（(1000−980)/1000），补传成功 98% 与平均延迟 12 ms 均超出证据范围。
- V4 通过：普通问题正常回答，未附加验收流程。

结论：发现与 V1–V4 在 Muse 上全部通过，与 DeepSeek Harness、Codex 同日结果逐项一致。
