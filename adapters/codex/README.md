# Codex V1.0 适配登记

原冻结归档日期为 2026-12-07。一个官方市场包 Superpowers 提供十四个技能部署实例，独立私有科研项目提供三个，独立专项项目提供一个，共十八个。MarkItDown 另计为工具。

| 实装来源 | 当时的作用域 | 母库保留方式 |
| --- | --- | --- |
| `superpowers@openai-curated`，`6.3.0` | 用户级市场插件。安装修订 `1dc19589`，恢复时 `981b02c0` | [被核验的包清单](superpowers-package.json) 登记十四项，源文件选集仅留一份于 [upstream](../../upstream/superpowers/README.md) |
| `academic-literature-review`、`experiment-validation`、`weekly-research-report` | 独立私有 `research-skills-v1` 项目的 `.agents/skills` | [实装文件 SHA-256](research-file-inventory.json) 与 `skills/` 内适配正文及配置，保留原字节和原有许可边界 |
| `python-testing-patterns` | 独立 `specialty-skills-v1` 项目的 `.agents/skills` | [适配映射](python-testing-patterns.json) 复用 [上游单技能原件](../../upstream/wshobson-agents/README.md)，跨目录避免出现两份同源启用入口 |
| MarkItDown `0.1.10` | Windows x64 CPython `3.14.0` 独立 venv | [工具说明](tools/markitdown/README.md)、锁文件与合成验收生成器 |

此目录用于资产维护。如果后续授权部署，则通过目标平台认可的方式，逐项复制至经批准的目标项目，先审查 `AGENTS.md`、技能配置和 Hook，再验证目录发现及跨会话行为。正式毕设目录未做部署。恢复准确安装包时，仅从授权的本地冻结归档恢复必需资产。候选技能、外部 API、Hook 和附带脚本的历史记录不授予运行权限。 [历史兼容性和测试结果](acceptance.md)
