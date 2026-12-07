# MarkItDown 独立转换工具

已验版本为 `0.1.10`，在 Windows x64 CPython `3.14.0` 独立 venv 使用 `docx,pdf,pptx,xlsx` extras。版本、哈希及传递依赖见 [依赖锁](requirements-lock.txt) 和 [当时的实装版本](versions.json)。35 个 Windows 兼容 wheel 保存在原始本地冻结包 `Offline-Dependencies/markitdown/`，此处只保存锁与验收代码。

有权限恢复到新隔离目录时，用该目录 Python 从已经校验的 wheelhouse 恢复，例如 `python -m pip --isolated install --no-index --find-links <wheelhouse> --only-binary=:all: --require-hashes -r requirements-lock.txt`，再运行 `python -m pip check`。需要验证时显式以 Unicode 方式运行 `python -X utf8 fixture_acceptance.py --artifacts <空目录> --wheelhouse <wheelhouse>`。生成器会写入该输出目录并用选定解释器调用本地转换命令。

DOCX、PDF、PPTX、XLSX、CSV 和中文 UTF-8 样本均有通过证据。纯图像 PDF 的 0 字节输出记录为无 OCR。文本页与图表复杂布局、Excel 缓存外的公式求值不在覆盖范围内。 [固定 PyPI 发行版](https://pypi.org/project/markitdown/0.1.10/)
