# DeepSeek Harness V1.0 文件校验记录

部署文件源自母库固定提交 `6260d89df59621e1682ef42850421edd8bd487d1`，下表路径以用户级技能根 `%USERPROFILE%\.dsh\skills` 为基准。15 项部署文件的 SHA-256 均与对应基准或来源文件一致。

## 既有技能哈希（6 项）

与母库 `registry/skills.csv` 的 `tracked_sha256` 对照。

| 文件 | SHA-256 |
| --- | --- |
| `verification-before-completion/SKILL.md` | `ba79997f3113b19b95aa50be3b0dbdd004abd402712372bf60ba3ff9891c087f` |
| `academic-literature-review/SKILL.md` | `0b48c029ee8f237ff4c7542240a49c96bff633634b751ef0085d6d12efadd626` |
| `experiment-validation/SKILL.md` | `d5fca5831940a64a169c59806e22b9b6f11d4d6e20b2613e8c38875f4b26921f` |
| `weekly-research-report/SKILL.md` | `6a27c356874126025a067a44e016b0518aef3978ccf8cf09f1a28c5f3a0f6986` |
| `systematic-debugging/SKILL.md` | `3596760ffebc4598777e21f70e4b6e76121bd02d232c7955ecc1acb93eb32044` |
| `pptx/SKILL.md` | `dd8f0dc9f43eb3f4c4914c629556e4acd80b37b01d3aaafb9e11d87cf8b07eba` |

## 既有许可证哈希（3 项）

与母库 `registry/upstream-sources.csv` 的 `license_sha256` 对照。

| 文件 | SHA-256 |
| --- | --- |
| `verification-before-completion/LICENSE` | `a37e0e9697144819e1d965176ac4ae5bc3fa02d11e7812036bbcadf6dafe2400` |
| `systematic-debugging/LICENSE` | `a37e0e9697144819e1d965176ac4ae5bc3fa02d11e7812036bbcadf6dafe2400` |
| `pptx/LICENSE` | `58d1e17ffe5109a7ae296caafcadfdbe6a7d176f0bc4ab01e12a689b0499d8bd` |

## 新增测试参考文件哈希（6 项）

本轮新增六条 Harness 部署核验记录。每项部署文件都与固定提交中的源文件逐字节一致，SHA-256 也与母库既有通用资产清单 `archives/manifests/tracked-assets-sha256.csv` 一致。

| 文件 | SHA-256 |
| --- | --- |
| `verification-before-completion/references/tests.md` | `093e9fbceee1460a5023801edcb44fafefe84dd5527eb9133684a376510a6ee4` |
| `academic-literature-review/references/tests.md` | `98b7161b3daf20f3e659835be47429d850c27368625d9b2086820a4639142744` |
| `experiment-validation/references/tests.md` | `c8032454a33c0c5ad1fbde617512c7ee78235ea11b4fd11d30c996cfeb9a3dfb` |
| `weekly-research-report/references/tests.md` | `2ad0872027a459b779e6e5452fa96447bf5e38c1b9780af2f3170c91bafd7e1a` |
| `systematic-debugging/references/tests.md` | `0158d997746a113c5a8946f2538952a9be03150079dd0accd0f7d6217e004e38` |
| `pptx/references/tests.md` | `e24d7493ed27558626f2b83d93e434a8f2b4ee2df1399ffc02ee8f6aa0a06157` |
