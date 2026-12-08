# 技能、来源与部署实例

`skills.csv` 中的 `skill_id` 标识可长期维护的技能工作流。`deployments.csv` 使用 `platform + deployed_name` 作为实例键。两项同名技能可以共享工作流 ID，仍各自保留平台、版本、路径、变体和源文件哈希。上游源码另按原仓库、固定提交及分发许可识别。

原始冻结入口与将来编辑的通用版本有独立字段。ChatGPT 冻结正文是通用维护基线，平台元数据用适配索引与正文关联。Codex 的官方 Superpowers 包作为一个来源，记录 14 个部署实例。Muse 沿用实际目录和 `skill.yaml` 的名称与触发标记。MarkItDown 是独立工具。

三份冻结 ZIP 留在本地。仓库内的选摘是部分来源文件，资料欠缺或需脱敏的实例保留真实部署记录和原始哈希。

`adapters/` 包含 12 个独立目录。`chatgpt`、`codex`、`muse` 保存部署资产。`deepseek-harness` 保存用户级部署记录，沿用通用技能文件。`gemini`、`gemini-cli`、`antigravity`、`claude`、`claude-code`、`deepseek`、`doubao`、`workbuddy` 只保留各自的 Reserved / Not Deployed README。以 [平台总账](../registry/platforms.csv) 和 [兼容性矩阵](../registry/compatibility-matrix.csv) 串联实际目录、历史实例和验证证据。
