# AGENTS.md

本倉庫是 `SanHsien/surgical-diff-audit`（公開、MIT），提供零依賴的 Git 外科手術式變更範圍審查 CLI（純 Python 標準函式庫 + `git`）。

## 硬性邊界

- 核心工具 `tools/audit_surgical_diff.py` 維持唯讀、零第三方執行期依賴，相容 Windows 11 原生執行與 `cp1252`/`cp950` 終端。
- 所有後續工作集中記於 [`ROADMAP.md`](ROADMAP.md)；完成或新增項目時同一個 commit 更新。
- PR 與推送一律指向 `SanHsien/surgical-diff-audit`。

## 驗證指令

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
python -m ruff check tools tests
```
