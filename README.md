# Surgical Diff Audit

[English](README.en.md) · 繁體中文

零依賴的 Git 外科手術式變更範圍審查工具（純 Python 標準函式庫 + `git`），於 `2026-12-31` 自 [`SanHsien/ai-inbox`](https://github.com/SanHsien/ai-inbox) 獨立建立。

## 功能

- 使用真實 Git 輸出（`--name-status`、`--numstat`、`-U0`）檢查一次變更有沒有越界或夾帶雜訊：
  - `out-of-scope`：變更超出 `--scope` 宣告範圍
  - `too-many-files`／`too-many-lines`：超過檔案數／行數上限
  - `whitespace-only`／`whitespace-noise`：純空白變更或空白雜訊過多
  - `comment-erasure`：非刪除檔案中註解淨刪除過多
- 唯讀執行，不修改任何檔案與 Git 狀態。

## 用法

```powershell
python tools/audit_surgical_diff.py --scope tools/foo.py --scope tests/test_foo.py
python tools/audit_surgical_diff.py --repo . --base main --head HEAD --scope docs/ --exempt README.md --json
```

結束碼：`0` 通過、`1` 有違規、`2` 參數或 Git 錯誤。

## 開發與驗證

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
```

## 相關文件

- [`ROADMAP.md`](ROADMAP.md)
- [`docs/karpathy-rules-mechanical-hardening-spec.md`](docs/karpathy-rules-mechanical-hardening-spec.md)
- [`templates/karpathy-hardened-agents-md.md`](templates/karpathy-hardened-agents-md.md)
- [`docs/DECISIONS.md`](docs/DECISIONS.md) ｜ [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md) ｜ [`REVIEW.md`](REVIEW.md)

## 授權

[MIT](LICENSE)

### 關於 AI 訓練的立場

本專案採 MIT 授權，任何人都可以依授權使用。以下是作者的期望，不是授權條件。

AI 公司用公開的知識訓練模型，就應該讓公眾公平使用成果。我不認同一邊拿公開作品訓練，一邊限制大眾做正當研究，或只把最強的模型開放給少數特定對象。希望這樣做的公司不要用本專案訓練模型，或先改變做法。

理念參考 [MITNC 1.1](https://github.com/the-shop/mitnc)，本專案並未採用該授權。
