# REVIEW — surgical-diff-audit

本文件記錄 `SanHsien/surgical-diff-audit` 自獨立建庫以來的審查結論、已修復項目與驗證證據。

## 1. 基準與來源

- 類型：自有獨立工具 repo（MIT License）
- 建立日期：2026-12-31
- 來源檔案（保留副本於來源專案以相容既有連結與測試）：
  - `tools/audit_surgical_diff.py`
  - `tests/test_audit_surgical_diff.py`
  - `docs/karpathy-rules-mechanical-hardening-spec.md`
  - `templates/karpathy-hardened-agents-md.md`
- 建庫與修復 commit：`85bda40`

## 2. 審查發現與修復

| ID | 嚴重度 | 檔案 | 問題描述 | 處置與狀態 |
| --- | --- | --- | --- | --- |
| SDA-01 | Low | `tools/audit_surgical_diff.py` | `ruff` `FURB188`：手寫前綴切片移除 `./` | 已改為 `p = p.removeprefix("./")`（`85bda40`，2026-12-31） |
| SDA-02 | Low | `tests/test_audit_surgical_diff.py` | 未使用的 `# noqa: E402` 及 3 處 `subprocess.run` 缺少明確 `check=False`（`PLW1510`） | 已移除無效 `noqa` 並補上 `check=False`（`85bda40`，2026-12-31） |
| SDA-03 | Low | `tests/test_repo_contracts.py` | 未使用的 `# noqa: E402` | 已移除（`85bda40`，2026-12-31） |
| SDA-04 | Info | 維護腳手架 | 補齊 Windows-only CI（pinned SHA）、CodeQL（`python`、`actions`）、`dependabot.yml`、`check_links.py`、`dev_check.ps1`、`AGENTS.md`、`ROADMAP.md`、`CHANGELOG.md`/`CHANGELOG.en.md`、`SECURITY.md`、`CONTRIBUTING.md`、`NOTICE.md`、`CODE_OF_CONDUCT.md` | 已於 `85bda40` 完成（2026-12-31） |

## 3. 本地驗證結果（`85bda40`）

- `pwsh -NoProfile -File tools/dev_check.ps1`：通過（60 tests，42.984s，`OK`；14 份維護文件 0 缺檔；CLI `--help` 正常）。
- `python -m ruff check tools tests`：`All checks passed!`。
- `PYTHONIOENCODING=cp1252` 連結檢查：通過（exit 0）。
- `tests/test_repo_contracts.py`：2 tests `OK`（`dependabot.yml` 已記錄 `freshness` 與 `multi-commit` 豁免原因）。

## 4. 遠端 CI 與安全告警

將於 push 與遠端檢查完成後補充實測狀態（若有告警或誤判會在此處逐項記錄）。

## 5. 殘留風險與限制

- 本 repo 為純 Python 標準庫 CLI，未安裝於全域 agent 目錄；`templates/karpathy-hardened-agents-md.md` 為範本文件，套用前仍需依目標 repo 情境調整。
- 歷史 git 紀錄從 `85bda40` 開始，未搬遷來源專案的早期 commit 歷史。
