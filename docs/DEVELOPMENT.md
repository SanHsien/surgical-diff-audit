# 開發與驗證（Development）

## 環境需求

- Python 3.11+
- Git（需於 `PATH` 可用）
- PowerShell 7（執行 `tools/dev_check.ps1`）

## 本機閘門

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
```

依序執行：

1. `python -m unittest discover -s tests -v`（含真實暫存 Git repo 測試與倉庫契約測試）
2. `python tools/check_links.py`（維護文件相對連結檢查）
3. `python tools/audit_surgical_diff.py --help`（CLI 入口 smoke）

與 `.github/workflows/ci.yml`（`windows-latest`、Python 3.11／3.12）執行同一組檢查。
