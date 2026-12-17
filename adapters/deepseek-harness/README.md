# DeepSeek Harness V1.0

六项私人技能已部署到 Windows 用户级目录 `%USERPROFILE%\.dsh\skills`。2026-12-17 由所有者审定冻结（以本次重新部署为准）。[验收摘要](acceptance.md)和[文件校验记录](hashes.md)记录本次交接基线。

[部署登记](../../registry/deployments.csv)中的 `deepseek-harness` 条目指向实际部署的 `core/skills/<skill-id>/SKILL.md`。六项目录共包含 6 个入口、6 份许可证和 6 个测试参考文件，共 18 项文件。部署字节取自母库固定提交 `99c35ab7a641c501caa499c5d1b2c798d219e12c`（2026-12-17 重新部署；上一版部署取自 `6260d89df59621e1682ef42850421edd8bd487d1`，为 1.0.0，共 15 项文件）。

## 恢复部署

在含固定提交的母库工作副本根目录执行以下 PowerShell 命令。命令将六个技能目录提取到隔离目录供复核。

```powershell
$source = '99c35ab7a641c501caa499c5d1b2c798d219e12c'
$skills = @(
    'academic-literature-review', 'experiment-validation', 'pptx',
    'systematic-debugging', 'verification-before-completion', 'weekly-research-report'
)
$paths = @($skills | ForEach-Object { "core/skills/$_" })
$stage = Join-Path $env:TEMP ('harness-v1-restore-' + [guid]::NewGuid())
New-Item -ItemType Directory -Path $stage -ErrorAction Stop | Out-Null
$zip = Join-Path $stage 'skills.zip'
git archive --format=zip "--output=$zip" $source -- $paths
if ($LASTEXITCODE -ne 0) { throw 'Git 归档导出失败' }
Expand-Archive -LiteralPath $zip -DestinationPath $stage -ErrorAction Stop
$skillRoot = Join-Path $stage 'core\skills'
Get-ChildItem -LiteralPath $skillRoot -Recurse -File | Get-FileHash -Algorithm SHA256
```

逐项核对输出的 18 个 SHA-256 与[文件校验记录](hashes.md)。确认目标下六个同名目录均空缺后，将 `$skillRoot` 下六个技能目录作为 `%USERPROFILE%\.dsh\skills` 的直接子目录复制，并复核目标文件哈希。在新会话中核对用户级发现及显式加载。

恢复前先检查目标目录。同名目录已存在时，先核对现有版本和哈希，再决定是否将其可逆地移出活动路径。回退时将本次恢复的目录移出活动路径，然后还原原先保留的目录。
