# 完整性核验

在仓库根运行 `python -B tools/verify_registry.py`。有已暂存文件时，以 `--staged` 扫描实际索引内容。完整 YAML 解析需 PyYAML，验证者记录实际解析方式与结果。
