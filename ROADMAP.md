# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。

## 現況

`2026-12-31` 自 `SanHsien/ai-inbox` 獨立建立 `SanHsien/surgical-diff-audit`（MIT），維持純 Python 標準函式庫 + `git` 零依賴架構，配置 Windows CI、CodeQL、Dependabot 與契約測試。

## 近期：可以直接動手

| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做

| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 評估新增 `--exclude-ext` 選項 | 實際審查需按副檔名略過生成產物（非註解規則）時 | 補雙向單元測試並通過 `dev_check.ps1` | 維護者 | `tools/audit_surgical_diff.py` |

## 刻意不做

| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 加入第三方 Python 依賴 | 核心審查器需零安裝離線於任何 Windows 11 Git repo 執行 | 確認標準庫無法解決之需求時 |
| 用 AST 全面重寫註解偵測 | 跨語言維護成本高；現行啟發式已明列限制 | 出現大量特定語言誤判回報時 |

## 維護方式

自有 repo，直推 `main`。改動後跑 `pwsh -NoProfile -File tools/dev_check.ps1` 與 `python -m ruff check tools tests`。
