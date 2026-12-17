# DeepSeek Harness V1.0 文件校验记录

部署文件源自母库固定提交 `99c35ab7a641c501caa499c5d1b2c798d219e12c`，下表路径以用户级技能根 `%USERPROFILE%\.dsh\skills` 为基准。18 项部署文件的 SHA-256 均与对应基准或来源文件一致。

上一版部署源自 `6260d89df59621e1682ef42850421edd8bd487d1`（15 项文件）。本次更新：academic-literature-review、experiment-validation、weekly-research-report 由 1.0.0 升至 1.0.2（泛化个人考研/毕设背景），三项各新增一份 MIT LICENSE 文件；其余 12 项文件逐字节不变。

## 技能哈希（6 项）

与母库 `registry/skills.csv` 的 `tracked_sha256` 对照。

| 文件 | SHA-256 |
| --- | --- |
| `verification-before-completion/SKILL.md` | `ba79997f3113b19b95aa50be3b0dbdd004abd402712372bf60ba3ff9891c087f` |
| `academic-literature-review/SKILL.md` | `abcad94a18ffa109366c3281f32995a633cb3cd496051f8b59396d49e41cabf0` |
| `experiment-validation/SKILL.md` | `e5a981b8be0851a2fa67a87dce6208711083a7f251ae047295a238ad934b6786` |
| `weekly-research-report/SKILL.md` | `d8eb2207153356936012cadad14af98b857a2a971276a86770c9cd7aec432bfb` |
| `systematic-debugging/SKILL.md` | `3596760ffebc4598777e21f70e4b6e76121bd02d232c7955ecc1acb93eb32044` |
| `pptx/SKILL.md` | `dd8f0dc9f43eb3f4c4914c629556e4acd80b37b01d3aaafb9e11d87cf8b07eba` |

## 许可证哈希（6 项）

| 文件 | SHA-256 |
| --- | --- |
| `verification-before-completion/LICENSE` | `a37e0e9697144819e1d965176ac4ae5bc3fa02d11e7812036bbcadf6dafe2400` |
| `academic-literature-review/LICENSE` | `b7dfdcbbda78d55384f5ea81f4d92fb2b5b3ba460ca76173776b906a110ccd9c` |
| `experiment-validation/LICENSE` | `b7dfdcbbda78d55384f5ea81f4d92fb2b5b3ba460ca76173776b906a110ccd9c` |
| `weekly-research-report/LICENSE` | `b7dfdcbbda78d55384f5ea81f4d92fb2b5b3ba460ca76173776b906a110ccd9c` |
| `systematic-debugging/LICENSE` | `a37e0e9697144819e1d965176ac4ae5bc3fa02d11e7812036bbcadf6dafe2400` |
| `pptx/LICENSE` | `58d1e17ffe5109a7ae296caafcadfdbe6a7d176f0bc4ab01e12a689b0499d8bd` |

其中 academic-literature-review、experiment-validation、weekly-research-report 三份 LICENSE 为 MIT（Copyright (c) 2026 Hernández Zhao），与母库各技能目录的 LICENSE 文件逐字节一致；其余三份与母库 `registry/upstream-sources.csv` 的 `license_sha256` 对照。

## 测试参考文件哈希（6 项）

每项部署文件都与固定提交中的源文件逐字节一致，SHA-256 也与母库既有通用资产清单 `archives/manifests/tracked-assets-sha256.csv` 一致。

| 文件 | SHA-256 |
| --- | --- |
| `verification-before-completion/references/tests.md` | `093e9fbceee1460a5023801edcb44fafefe84dd5527eb9133684a376510a6ee4` |
| `academic-literature-review/references/tests.md` | `98b7161b3daf20f3e659835be47429d850c27368625d9b2086820a4639142744` |
| `experiment-validation/references/tests.md` | `c8032454a33c0c5ad1fbde617512c7ee78235ea11b4fd11d30c996cfeb9a3dfb` |
| `weekly-research-report/references/tests.md` | `2ad0872027a459b779e6e5452fa96447bf5e38c1b9780af2f3170c91bafd7e1a` |
| `systematic-debugging/references/tests.md` | `0158d997746a113c5a8946f2538952a9be03150079dd0accd0f7d6217e004e38` |
| `pptx/references/tests.md` | `e24d7493ed27558626f2b83d93e434a8f2b4ee2df1399ffc02ee8f6aa0a06157` |
