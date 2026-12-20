"""Offline unit tests."""
from pathlib import Path
import sys
import unittest
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import json
import subprocess

import security_check


SAMPLES = {
    "subprocess_shell_true": ".".join(("subprocess", "run('stub', " + "=".join(("shell", "True")) + ")")),
    "hardcoded_gh_token": "_".join(("gh" + "p", "A" * 24)),
    "hardcoded_aws_key": "AK" + "IA" + "Z" * 16,
    "private_key_block": " ".join(("-" * 5 + "BEGIN", "PRIVATE", "KEY" + "-" * 5)),
}


class SecurityCheckTests(unittest.TestCase):
    def test_rules_recognize_synthetic_markers(self):
        for rule, sample in SAMPLES.items():
            with self.subTest(rule=rule):
                self.assertEqual(security_check.scan_text(sample), [rule])

    def test_clean_text_and_short_marker(self):
        self.assertEqual(security_check.scan_text("print('hello')\n" + "_".join(("gh" + "p", "short"))), [])

    def test_scan_only_supported_extensions_outside_ignored_trees(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for relative in ("app.PY", "notes.txt", ".git/config.json", "__pycache__/sample.py"):
                file = root / relative
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(SAMPLES["hardcoded_gh_token"], encoding="utf-8")
            self.assertEqual(security_check.scan_dir(root), [
                {"file": "app.PY", "rules": ["hardcoded_gh_token"]}
            ])

    def test_cli_reports_findings_and_exit_status(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "app.py"
            command = [sys.executable, "-B", security_check.__file__, str(root)]
            path.write_text("print('ok')", encoding="utf-8")
            clean = subprocess.run(command, capture_output=True, text=True, timeout=10)
            self.assertEqual(clean.returncode, 0, clean.stderr)
            self.assertTrue(json.loads(clean.stdout)["pass"])
            path.write_text(SAMPLES["private_key_block"], encoding="utf-8")
            flagged = subprocess.run(command, capture_output=True, text=True, timeout=10)
            self.assertEqual(flagged.returncode, 1, flagged.stderr)
            self.assertFalse(json.loads(flagged.stdout)["pass"])
            self.assertNotIn(SAMPLES["private_key_block"], flagged.stdout)
