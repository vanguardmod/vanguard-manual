"""Unit tests of tools/mod_source.py (the MOD_SOURCE pin parser).

Run by `make check` and ci.yml together with the gen_reference tests.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mod_source  # noqa: E402

SHA = "0123456789abcdef0123456789abcdef01234567"


class ParseTest(unittest.TestCase):
    def test_latest(self):
        self.assertEqual(mod_source.parse("# c\n\nlatest\n"), ["--latest"])

    def test_pinned(self):
        self.assertEqual(mod_source.parse(f"v0.24.0 {SHA}\n"),
                         ["--tag", SHA, "--ref-name", "v0.24.0"])

    def test_first_pin_line_wins(self):
        self.assertEqual(mod_source.parse(f"latest\nv0.24.0 {SHA}\n"), ["--latest"])

    def test_hotfix_and_rc_tags(self):
        for tag in ("v0.5.2.3", "v0.24.0-rc1"):
            self.assertEqual(mod_source.parse(f"{tag} {SHA}")[-1], tag)

    def test_rejects_bad_pins(self):
        # Branch names and short shas are refused on purpose (moving or
        # ambiguous source = PDFs that cannot be reproduced).
        for bad in ("", "# only a comment", "main", f"0.24.0 {SHA}",
                    "v0.24.0 main", "v0.24.0 0123abc", f"v0.24.0 {SHA} extra",
                    f"v0.24.0 {SHA.upper()}"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                mod_source.parse(bad)

    def test_repo_pin_file_parses(self):
        # The committed MOD_SOURCE itself must always be valid.
        root = Path(__file__).resolve().parent.parent
        mod_source.parse((root / "MOD_SOURCE").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
