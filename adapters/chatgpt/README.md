# ChatGPT V2.0 冻结适配

ChatGPT 冻结记录有 **14 项历史部署**。当前母库保留 **13 项可重新组装的适配目录**。`presentation-design` 只登记其来源、已安装版本、许可与 SHA-256，五个适配文件继续保存在本地冻结 ZIP。

`asset-map.csv` 给出冻结包成员、母库文件、恢复时相对于单个技能根的路径和原 SHA-256。正文、测试方法和对应许可证在 `core/skills/<name>/`，OpenAI 扩展的 `agents/openai.yaml` 和所引用的原始图标在 `adapters/chatgpt/skills/<name>/`。分目录仅用于版本管理，映射中的 56 个原文件保留原字节和换行。目录布局不改变原正文中的相对引用。

恢复选中技能时，先核对对应映射行和许可证，在新的本地目录按 `restored_skill_relative_path` 合并核心与 OpenAI 文件，再核对所有文件哈希。`presentation-design` 的原始冻结文件从已核对 SHA-256 的本地 ZIP 恢复。任何实际导入或覆盖都要单独确认目标界面和名称冲突。

源 OpenAI 元数据保留其产品字段和 `allow_implicit_invocation: true`。母库记录的历史 Work 行为来自源验收，普通独立 Chat 的发现、显式加载、自动触发与自动化兼容仍待实测；产品声明不构成其他平台的安装记录。

旧报告把 Work 的实装读回和基于虚构输入的行为抽查与独立 Chat 验收分开。PPTX 测试覆盖原生对象、图表、备注、重开与逐页渲染，桌面 PowerPoint 仍待实开。源报告含账户内技能链接标识和具体自动化名称，完整文件继续保存于原冻结 ZIP。
