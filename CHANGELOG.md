# Changelog

## v1.0.3

- Quick Start V1–V4 四平台实测结果（2026-12-17）已写入 registry/compatibility-matrix.csv 及各平台验收文档：Muse、DeepSeek Harness、Codex 三路发现与 V1–V4 全部通过；ChatGPT 网页版普通新聊天（Instant）按名发现与 + 菜单显式选用均未加载已安装技能文件（V1 行为正确但归属未证实，V4 通过，V2/V3 未测）。详见 adapters/muse/README.md、adapters/deepseek-harness/acceptance.md、adapters/codex/acceptance.md、adapters/chatgpt/README.md。
- DeepSeek Harness V1.0 冻结已于 2026-12-17 经所有者审定：六项用户级部署由固定提交 6260d89（1.0.0）重新部署为 99c35ab（1.0.2），18 项文件哈希全数通过；Quick Start 发现与 V1–V4 在 DeepSeek Harness（blank-ws，DeepSeek-V4.1-Flash Max）上全部通过，与 Muse 侧结果一致。详见 adapters/deepseek-harness/acceptance.md。
- 母库登记更新为 27 种技能、46 个部署实例、44 个保留入口，覆盖 4 个已部署平台及 8 个预留平台。
- ROADMAP.md 与 README.md 的滞后表述已修正：Roadmap 由“v1.0.1 发版前草稿”更新为 v1.0.2 已发版状态，已办事项标为完成；README 英文部分去掉残留的草稿口径与旧版本号，并写明 2026-12-17 实际重跑的范围（Suite 1 与四平台 Quick Start）与未重跑的范围。此为纯文档修订，无技能内容变化。
- 本版本只含文档修订。v1.0.2 Release 正文所述“ChatGPT 尚未测试”已过期，以本版本说明为准：ChatGPT 网页版普通新聊天的发现未通过，详见 adapters/chatgpt/README.md。

## v1.0.2

- 八项原创技能（academic-defense、academic-literature-review、english1-analysis、experiment-validation、npee-math1-tutor、performance-evaluation、scut-811-tutor、weekly-research-report）由 1.0.1 升至 1.0.2：按所有者 2026-12-17 的决定，泛化个人考研/毕设背景——移除目标院校与专业代码、考试年份、单科与总分目标及毕设正式题名，改为由用户本次提供；工作流程无功能变化。
- 技能 ID 与目录名未改（例如 scut-811-tutor）：改名会破坏 registry 引用，故只改正文内容；ESP-NOW 作为通用技术示例仍保留在 systematic-debugging 及 Codex 的 esp-now-evidence.md 参考文件中。
- registry 哈希、部署版本与 maintained_version 同步更新；Suite 1 在新 head 上重跑通过（见发布说明）。
- npee-politics-tutor 未含个人背景内容，仍为 1.0.1。
- DeepSeek Harness 用户级已安装副本由 1.0.0 重新部署为 1.0.2（来源固定提交 99c35ab…，2026-12-17）；三项原创技能升至 1.0.2，各新增 MIT LICENSE 文件；adapters/deepseek-harness/hashes.md、README.md 与 acceptance.md 同步更新为 18 项文件，冻结已于同日经所有者审定。

## v1.0.1

- 九项原创技能（academic-defense、academic-literature-review、english1-analysis、experiment-validation、npee-math1-tutor、npee-politics-tutor、performance-evaluation、scut-811-tutor、weekly-research-report）由 1.0.0 升至 1.0.1，仅按 MIT License（Copyright (c) 2026 Hernández Zhao）重新许可，无功能变化。
- 每项技能目录新增 LICENSE 文件；规范正文与适配副本的版本号与许可声明同步更新；registry 哈希、部署版本与 maintained_version 同步更新。
- 2026-12-07 冻结快照（三份 ZIP：ChatGPT V2.0、Codex V1.0、Muse V1.0）保持 1.0.0 原字节与哈希不变，作为历史快照，不覆盖、不更新。
- DeepSeek Harness 用户级已安装副本仍为 1.0.0（取自固定提交，见 adapters/deepseek-harness/hashes.md），待重新部署后更新；本次不改动 hashes.md。

## v1.0.0

- 建立技能规范、冻结来源、平台部署实例和第三方资产的独立登记。
- 建立 ChatGPT V2.0、Codex V1.0 及 Muse V1.0 的可追溯基线。
- 记录适配差异、项目内发现、行为验证范围、许可扣留及原始备份恢复方法。
