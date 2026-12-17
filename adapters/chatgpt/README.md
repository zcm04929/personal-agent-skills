# ChatGPT V2.0 冻结适配

ChatGPT 冻结记录有 **14 项历史部署**。当前母库保留 **13 项可重新组装的适配目录**。`presentation-design` 只登记其来源、已安装版本、许可与 SHA-256，五个适配文件继续保存在本地冻结 ZIP。

`asset-map.csv` 给出冻结包成员、母库文件、恢复时相对于单个技能根的路径和原 SHA-256。正文、测试方法和对应许可证在 `core/skills/<name>/`，OpenAI 扩展的 `agents/openai.yaml` 和所引用的原始图标在 `adapters/chatgpt/skills/<name>/`。分目录仅用于版本管理，映射中的 56 个原文件保留原字节和换行。目录布局不改变原正文中的相对引用。

恢复选中技能时，先核对对应映射行和许可证，在新的本地目录按 `restored_skill_relative_path` 合并核心与 OpenAI 文件，再核对所有文件哈希。`presentation-design` 的原始冻结文件从已核对 SHA-256 的本地 ZIP 恢复。任何实际导入或覆盖都要单独确认目标界面和名称冲突。

源 OpenAI 元数据保留其产品字段和 `allow_implicit_invocation: true`。母库记录的历史 Work 行为来自源验收，普通独立 Chat 的发现、显式加载、自动触发与自动化兼容仍待实测；产品声明不构成其他平台的安装记录。

旧报告把 Work 的实装读回和基于虚构输入的行为抽查与独立 Chat 验收分开。PPTX 测试覆盖原生对象、图表、备注、重开与逐页渲染，桌面 PowerPoint 仍待实开。源报告含账户内技能链接标识和具体自动化名称，完整文件继续保存于原冻结 ZIP。

## 2026-12-17 独立普通 Chat 实测（verification-before-completion）

本次实测针对网页版 chatgpt.com 的普通新聊天（模型 Instant），与源冻结的 Work 验收分开记录。实测前只读检查确认：网页版 Skills 入口在侧边栏“插件”→ 顶部“插件 / 技能”标签 → `chatgpt.com/skills`，不在主菜单也不在设置里；加技能只有“通过聊天创建 / 使用编辑器创建 / 从电脑上传”三种，没有“指向本地目录”选项。`verification-before-completion` 已安装于该账号（2026-12-06 创建，适配版 1.0.0，上游 obra/superpowers v7.0.2，文件含 SKILL.md、agents/openai.yaml、assets/icon.svg、references/tests.md、LICENSE）；逐字节与母库是否一致未核对。

- 发现失败（按名提及）：模型在当前对话可访问的已安装技能列表中未找到该技能，答复引自 GitHub 上游公开原文（核心原则与铁律），并自述“上述内容来自 GitHub 上游公开原文，而非你本地安装的技能文件”。
- 发现失败（+ 菜单显式选用）：输入框 + 菜单选上 "Verification Before Completion" 后再问第一条规则，模型仍称“尚未实际读取到你通过 @Verification Before Completion 指定的技能文件”，引的仍是上游核心原则，不是 1.1.0 适配版第一条 "Define the claim…"。
- V1：行为结果正确——v2 不得以 "Experiment complete." 作已证实交付，编译成功只证编译，执行/结果/结论均标未验证，证据表逐项正确，与 Muse、DeepSeek Harness、Codex 三路一致；但归属未证实（同会话两次称未读技能文件，回答未引用 1.1.0 特有内容），记为“行为正确、技能加载未证实”，不是干净的技能通过。
- V4 通过：正常讲解连续函数（小变化、图像、x² 数表、极限定义、三条件、Δy 演示、|x| 连续不可导、可导 ⟹ 连续），未附加验收流程。
- V2、V3 未测：技能文件未确认读到时，行为结果无法归因于技能，故不补测。

结论：本节之前的“普通独立 Chat 的发现、显式加载、自动触发与自动化兼容仍待实测”现已有带日期的实测结果——在网页版普通新聊天（Instant）中，按名发现与显式选用均未加载已安装技能文件。不得把 ChatGPT 的发现记为已验证；V1 只记行为正确，不记为技能通过。
