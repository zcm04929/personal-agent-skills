# Personal Agent Skills Repository

这个私有母库用于维护考研学习、科研和工程开发的技能正文、第三方来源、平台适配及独立验收资料。V1.0 的起点是三个已冻结平台版本，安装和运行实测以各平台的原始验收证据为准。

| 目录 | 用途 |
| --- | --- |
| `core/skills/` | 从 ChatGPT V2.0 导入的通用技能基线。内容按冻结文件字节校验 |
| `upstream/` | 已有第三方材料的许可、固定来源和可保留的部分源码 |
| `adapters/` | 12 个平台目录。ChatGPT、Codex、Muse、DeepSeek Harness 保存历史部署记录。其余八个平台只保留 Reserved / Not Deployed 说明 |
| `registry/` | 统一技能 ID、部署映射、来源、兼容性、GitHub Star 候选和遗留事项 |
| `tests/`、`tools/` | 已审查的试验来源、静态兼容性和完整性核验工具 |
| `archives/manifests/` | 原始 ZIP 校验信息、来源文件哈希和恢复记录 |

V1.0 登记 27 种技能工作流和 46 个历史部署实例。44 个实例保留了入口原文件，另两项有部署记录与原始哈希。MarkItDown 单列在 Codex 工具目录。

实际部署及预留目录统一登记在 [平台总账](registry/platforms.csv)。发现、执行、自动触发与跨会话证据见 [兼容性矩阵](registry/compatibility-matrix.csv)。

先查 [架构与映射](docs/architecture.md)，再按 [维护办法](docs/maintenance.md) 修改。运行 `python -B tools/verify_registry.py` 做本地仓库核验。原始备份、运行虚拟环境、真实实验数据与会话记录按 [数据边界](docs/security-policy.md) 保持本地。
