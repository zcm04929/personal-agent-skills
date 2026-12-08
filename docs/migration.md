# 迁移基线

迁移三份冻结 ZIP 时，先读取 `archives/manifests/` 和对应的适配索引。DeepSeek Harness 使用[适配说明](../adapters/deepseek-harness/README.md)登记的固定 Git 提交。冻结包内平台配置是历史资料，按当前平台授权和隔离要求使用。源 ZIP 和原安装均不随母库提交而变化。

需要跨平台迁移时，从统一 ID 找到正文和证据，记录目标平台支持的入口、配置格式、调用与版本。对 Muse 保留 manifest 中的 `include_in_prompt`。对 Codex 保留项目级与用户级区别。对 ChatGPT 保留已核实的平台元数据。

带身份信息或许可待确认的原件留本地。候选脱敏文件标明改动、原始哈希和未部署状态。缺失的原始许可证、未验触发和来源提交不得凭推测补齐。
