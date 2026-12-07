# Superpowers 上游记录

此处的选集取自 Codex 官方市场冻结快照 `superpowers@openai-curated` `6.3.0`，恢复修订 `981b02c0`。原始上游项目为 obra/superpowers。选集保留 73 个已核验原始文件中的 58 个，包含 14 项部署实例中的 13 个源码入口及相应参考。源文件原 SHA、选入及扣留列表见 [实装包清单](../../adapters/codex/superpowers-package.json)。市场短修订不用于推断上游 commit。 [官方市场源](https://github.com/openai/plugins) · [上游项目](https://github.com/obra/superpowers)

个人 ChatGPT 和 Muse 版本引用的是另一条固定上游谱系。ChatGPT 记录 `verification-before-completion` 与 `systematic-debugging` 来自 `v7.0.2`，提交 `22f0b463e7a5e579904dd6211a520321035526f7`。原入口 Git blob 分别为 `7d45333cc4a49c57a80df6c1fe2fa777a207afbc` 与 `62fc752aaef59a8bbed5d305f4cadc60f8ae07ed`。Muse 的 `verification_before_completion` 借由同一 ChatGPT 适配谱系，已冻结版本为 `1.1.0`。个人适配含中文流程与证据要求，保持独立身份。 [固定 v7.0.2 对应树](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills)

市场快照声明 MIT，所选文件随附原许可证。`writing-skills` 关联外部文档全文，复用范围未证，源文件只留本地。包含上游联系信息的原包 manifest、项目元数据及市场展示资源也在本地，快照档案不构成完整插件。原生安装应使用原冻结包或对应官方市场。

静态审查结果为 **REVIEW**（若拟运行）。例如 `skills/brainstorming/visual-companion.md` 描述可选浏览器伴侣，其本地服务生成会话密钥，部分浏览器路径加载品牌资源。Git 分支技能含推送示例，子代理流程和辅助脚本会创建临时项目状态。源码保留不授权启动服务、执行 shell 示例、暴露工作区、推送或修改配置。本次导入没有启动任何组件。
