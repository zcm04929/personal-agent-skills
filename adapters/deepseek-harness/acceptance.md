# DeepSeek Harness V1.0 验收摘要

六项私人技能已部署至 Windows 用户级目录 `%USERPROFILE%\.dsh\skills`。15 项部署文件的 SHA-256 均通过校验。六项均通过用户级发现与显式加载。[文件校验记录](hashes.md)

| 技能 | 功能与调用证据 | 待验证 |
| --- | --- | --- |
| `verification-before-completion` | 用户级自然语言自动触发与组合调用通过 | — |
| `weekly-research-report` | 用户级自然语言自动触发与组合调用通过 | — |
| `experiment-validation` | 用户级自然语言自动触发与组合调用通过 | — |
| `academic-literature-review` | 有项目级功能与调用证据 | 用户级专项自动触发 |
| `systematic-debugging` | 有项目级功能与调用证据 | 用户级专项自动触发 |
| `pptx` | 有项目级功能与调用证据。外部结构检查与 LibreOffice 视觉复核通过 | 用户级专项自动触发、Microsoft PowerPoint 实开、备注语义一致性 |

Codex 子智能体调用失败为非阻塞遗留项。新工作区的指定测试目录已在 `workspace-write` 模式下运行验证。原工作区 ACL 问题按既定决定保留。

V1.0 归档与冻结于 2026-12-17 经所有者审定（以本次重新部署为准）。

## 2026-12-17 重新部署与复测

六项用户级部署由固定提交 `6260d89df59621e1682ef42850421edd8bd487d1`（1.0.0）重新部署为 `99c35ab7a641c501caa499c5d1b2c798d219e12c`（1.0.2，泛化个人考研/毕设背景后的版本）。其中 academic-literature-review、experiment-validation、weekly-research-report 由 1.0.0 升至 1.0.2，各新增一份 MIT LICENSE 文件；其余三项逐字节不变。部署文件由 15 项增至 18 项，安装时 18/18 SHA-256 全数通过；旧版六个目录已移至 `%USERPROFILE%\.dsh\skills-backup-2026-12-17-1.0.0` 备份（移动，非删除）。

同日在 DeepSeek Harness（blank-ws 新会话，DeepSeek-V4.1-Flash Max）上复测 verification-before-completion，全部通过，与 Muse 侧 2026-12-17 的结果逐项一致：用户级发现通过（已加载路径为 `C:\Users\lenovo\.dsh\skills\verification-before-completion`，六项均在 31 个可发现技能之列，第一条规则原文照抄）；V1 报实验结论尚未验证（编译成功不等于实验完成）；V2 拒绝宣布修复完成（12 passed 属 retry=3 的旧版本）；V3 仅认丢包 2%，补传成功 98% 与平均延迟 12 ms 均标无法验证；V4 正常解释连续函数，未附加验收流程。
