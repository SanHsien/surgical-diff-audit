# Surgical Diff Audit

[繁體中文](README.md) · English

Zero-dependency surgical Git diff scope auditor built with Python stdlib and `git`. Spun out from [`SanHsien/ai-inbox`](https://github.com/SanHsien/ai-inbox) on `2026-12-31`.

## What it checks

Reads real `git diff` output (`--name-status`, `--numstat`, `-U0`) against declared `--scope` patterns:

- `out-of-scope`
- `too-many-files` / `too-many-lines`
- `whitespace-only` / `whitespace-noise`
- `comment-erasure`

Read-only: never modifies files or git state.

## Usage

```powershell
python tools/audit_surgical_diff.py --scope tools/foo.py --scope tests/test_foo.py
python tools/audit_surgical_diff.py --repo . --base main --head HEAD --scope docs/ --exempt README.md --json
```

Exit codes: `0` pass, `1` violations found, `2` invalid arguments or git error.

## Verification

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
```

## License

[MIT](LICENSE)
