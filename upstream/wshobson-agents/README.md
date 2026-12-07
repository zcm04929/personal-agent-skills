# wshobson/agents 单技能来源

实际部署技能为 `plugins/python-development/skills/python-testing-patterns/`。固定提交 `e66c24f24d475dff3d34cc3042038b4003ced44e`，原宿主 Python Development `1.2.4`。技能未自行编号，以入口 SHA-256 `a1020718f31629c2a5b20731cad1804dbb81b18800495c5cebdf16e6cac9c175` 固定。此前审查源码与实装冻结入口字节相同。 [固定路径](https://github.com/wshobson/agents/tree/e66c24f24d475dff3d34cc3042038b4003ced44e/plugins/python-development/skills/python-testing-patterns)

保留三份原 Markdown 和原 MIT License。 [实装映射及文件 SHA](../../adapters/codex/python-testing-patterns.json) · [专项方法和依赖](../../adapters/codex/tests/python-testing-patterns/README.md)

参考中的示范 API 与测试密钥是测试占位符，CI 和覆盖率上传属于上游样例。拟运行时按用户授权审查目标与依赖。冻结案例只使用本地 `pytest` 与合成 CSV，无额外插件配置、Hook、MCP 或宿主框架。
