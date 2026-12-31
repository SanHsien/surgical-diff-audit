from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_links


class RepoContractsTests(unittest.TestCase):
    def test_required_governance_files_exist(self) -> None:
        required = (
            "README.md",
            "README.en.md",
            "AGENTS.md",
            "ROADMAP.md",
            "LICENSE",
            "NOTICE.md",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "CODE_OF_CONDUCT.md",
            "CHANGELOG.md",
            "CHANGELOG.en.md",
            "docs/DECISIONS.md",
            "docs/DEVELOPMENT.md",
            "REVIEW.md",
            ".github/dependabot.yml",
            ".github/workflows/ci.yml",
            ".github/workflows/codeql.yml",
            ".cursor/rules/no-upstream-pr.mdc",
            "tools/audit_surgical_diff.py",
            "tools/check_links.py",
            "tools/dev_check.ps1",
        )
        for rel in required:
            with self.subTest(path=rel):
                self.assertTrue((ROOT / rel).is_file(), f"missing required file: {rel}")

    def test_docs_have_no_broken_relative_links(self) -> None:
        for doc in check_links.iter_documents(ROOT):
            with self.subTest(doc=str(doc.relative_to(ROOT))):
                self.assertEqual(check_links.check_document(doc, ROOT), [])


if __name__ == "__main__":
    unittest.main()
