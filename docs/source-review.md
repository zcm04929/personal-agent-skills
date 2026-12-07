# 技能内容与归档安全审查

本轮在独立项目外按 `codex-security:check-skills` 审查拟入库内容。起点为原 ZIP 及固定上游版本。实际检查入口、元数据、依赖、可见脚本、资源、许可和发布边界。归档许可判断与未来运行许可分别记录。

| 审查对象 | 归档决定及运行边界 |
| --- | --- |
| ChatGPT 13 个可保留入口与平台资源 | **PASS**。按原始哈希保留内容、测试参考、YAML、图标和可用许可。界面与策略元数据未修改。原历史报告中账户内链接和自动化资料留本地 |
| ChatGPT `presentation-design` | **REVIEW**。冻结版及固定来源标注 AGPL-3.0，有许可和改写记录。现有资产的完整分发义务尚未核定，仅登记定位、版本及哈希 |
| Codex 13 个 Superpowers 原生源码入口 | **REVIEW**。经审查作为私有源码参考保留。这些不是当前项目的可发现技能。归档没有完整插件安装器、应用清单或自动 Hook。部分内容可建议启动本地服务、安装依赖、接触浏览器或推送 Git。未来使用这些选项各需相应授权 |
| Codex `writing-skills` | **REVIEW**。依赖的第三方文档全文复用范围待核，整项留本地，记录历史部署与原始哈希 |
| Codex 个人科研与 Python 专项 | **PASS**。保留项目级来源和合成样例，历史试验日志只取不含会话或身份信息的结果摘要。专项源文件中演示邮箱及密钥值属于合成占位示例 |
| Muse 8 个适配 | **PASS**。按原始字节保留正文、YAML、合成测试及原有 MIT 许可证。只有 `verification_before_completion` 的 `include_in_prompt` 为 true。包内旧历史报告留本地 |
| Anthropic PPTX、Guizang、Baoyu 上游 | **REVIEW**。Anthropic 仅保留已校验原入口和 Apache-2.0 许可，用于追溯，原入口依赖的脚本与资产未保留。Guizang 和 Baoyu 的上游原文仅登记。原始节目、源码和适配分别计数 |

需要单独授权的示例包括 [Superpowers 可视助手](../upstream/superpowers/6.3.0-openai-curated-981b02c0/skills/brainstorming/SKILL.md) 所建议的本地服务与浏览器行为、[Git 工作树设置](../upstream/superpowers/6.3.0-openai-curated-981b02c0/skills/using-git-worktrees/SKILL.md) 所列依赖安装，以及 [分支交付](../upstream/superpowers/6.3.0-openai-curated-981b02c0/skills/finishing-a-development-branch/SKILL.md) 的分支推送流程。本库中的内容不能替代账户权限和用户授权。

保留的学习目标及研究题名是履行技能职责所用的最小上下文。归档使用纯文本配置与 SVG，无会话日志、凭据、原始 ZIP 或大型离线依赖。见 [安全策略](security-policy.md) 与 [上游登记](../registry/upstream-sources.csv)。
