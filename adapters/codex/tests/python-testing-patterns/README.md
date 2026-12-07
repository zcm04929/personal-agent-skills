# Python 单技能专项回归

`replay.py` 与 `test_replay.py` 保存 2026-12-07 冻结包中自制的序号重放试验。之前在隔离 Python 3.14 venv 使用 `pytest 9.2.0`，两次执行 `python -m pytest -p no:cacheprovider -q` 均为 10 项通过、退出 0，修改输入的负控在独立副本按预期退出 1。本次母库验收未执行历史测试。

在新隔离环境复核时，先校验本地 6 个专项 wheel 与 [SHA-256](wheel-SHA256SUMS.txt)，再从 wheelhouse 通过 `--no-index --only-binary=:all:` 和 [锁文件](requirements-test.lock.txt) 安装依赖，禁用 pytest 外部插件自动加载。试验数据为合成记录，不代表无线通信或实际毕设实验。
