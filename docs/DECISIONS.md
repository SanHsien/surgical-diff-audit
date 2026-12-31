# 設計決策（Decisions）

## 2026-12-31：自 `ai-inbox` 獨立為公開工具倉庫

- **決定**：將 `tools/audit_surgical_diff.py`、真實暫存 Git 測試與對應規格文件獨立建立 `SanHsien/surgical-diff-audit`（MIT），`ai-inbox` 保留副本以相容既有筆記連結。
- **理由**：零依賴純標準函式庫工具，跨任何 Git repo 可獨立使用與演進，不應長期綁定情報分析庫。
- **不採用做法**：不引入 `pytest`／第三方依賴作為執行期或 CI 必要項，維持標準庫 `unittest` 零安裝可跑。
