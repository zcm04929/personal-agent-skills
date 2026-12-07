# Codex 冻结验收和兼容性摘录

状态来自 2026-12-07 的既有验收。本次母库导入复核 ZIP、清单及所选源文件的字节，未重演模型调用、安装或部署。

| 组件 | 已观察证据 | 遗留边界 |
| --- | --- | --- |
| Superpowers 原生包 | 默认目录扫描 15 项，其中 Superpowers 0 项。仅验收进程切换本地目录后发现 Superpowers 全部 14 项，含独立回合结构化显式调用 `writing-plans`、实际返回计划。默认目录下显式短提示和需求描述分别引导模型通过实装缓存读取 `writing-plans` 与 `brainstorming` | 常规桌面新会话目录发现及原生自动加载待验。其余原生技能未逐项重新执行或跨会话验收。 [官方技能调用协议](https://learn.chatgpt.com/docs/app-server#skills) |
| 合成序号缺失检测 | 初始红测 9 项退出 1，绿测 9 项退出 0。独立审查记录了整数子类问题，回归复现退出 1，修复后完整套件 10 项退出 0。线性参考比较 4,686 次穷举和 512 次固定种子合成样本，全部通过。最终本地提交 `b7fc0ad50295020a774dadede1edf123e57bed33` | 原合成 Git bundle 本地保留。无正式固件、无线链路或 ESP32 实物数据证据 |
| 三项个人科研技能 | 私有科研项目范围发现 3 项，项目外未发现，当前会话读实装入口并完成各自抽样。个人冻结流程引用了 Superpowers 的通用交付核验和根因调查，个人实验证据规范本身继续保留 | 独立模型会话的自动发现后加载、自动触发和实物验证待验 |
| `python-testing-patterns` | 项目范围发现，独立 `pytest 9.2.0` venv 中两次各 10 项通过，隔离负控 1 项预期失败 | 独立新模型会话加载待验。 [合成专项测试](tests/python-testing-patterns/README.md) |
| MarkItDown | 安装版本及 `pip check` 退出 0，真实格式自制样本共九项断言退出 0。其中五种文件格式和中文 UTF-8 满足相应断言，扫描 PDF 无 OCR 的空输出为能力边界 | 对复杂布局、无缓存公式、图表原样恢复、实物实验均不作外推。 [恢复工具及限制](tools/markitdown/README.md) |

正式毕设项目级部署和 ESP32 实物硬件试验维持未完成。原始 JSONL、运行中间日志、冻结 ZIP、虚拟环境和离线 wheelhouse 均留本地。后续需要从授权本地冻结包复查轨迹时，以顶层 `Archive-SHA256SUMS.txt` 和原 `Deployment-Evidence/V1-Freeze-SHA256SUMS.txt` 定位。
