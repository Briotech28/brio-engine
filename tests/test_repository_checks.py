import shutil
import tempfile
from pathlib import Path
import unittest

from scripts.check_repository import ROOT, check_migrations
from scripts.scan_secrets import findings, scan_paths


class RepositoryChecks(unittest.TestCase):
    def test_migration_rejections(self):
        for name in ("0003_gap.sql", "0001_duplicate.sql", "bad.sql"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as folder:
                directory = Path(folder)
                shutil.copyfile(ROOT / "migrations/0001_phase0_core.sql", directory / "0001_phase0_core.sql")
                (directory / name).write_text("SELECT 1;", encoding="utf-8")
                with self.assertRaises(ValueError):
                    check_migrations(directory)

    def test_additive_migration_and_original_integrity(self):
        with tempfile.TemporaryDirectory() as folder:
            directory = Path(folder)
            original = directory / "0001_phase0_core.sql"
            shutil.copyfile(ROOT / "migrations/0001_phase0_core.sql", original)
            (directory / "0002_example.sql").write_text("SELECT 1;", encoding="utf-8")
            self.assertEqual(check_migrations(directory), 2)
            original.write_text("SELECT 2;", encoding="utf-8")
            with self.assertRaises(ValueError):
                check_migrations(directory)

    def test_secret_patterns_without_real_credentials(self):
        examples = [
            "ghp_" + "x" * 36,
            "-----BEGIN " + "PRIVATE KEY-----",
            "https://" + "fixture:nonfunctional@example.invalid",
            'password = "' + "synthetic-value" + '"',
            "https://example.invalid/?X-Amz-Signature=" + "0" * 64,
            "AKIA" + "X" * 16,
        ]
        for example in examples:
            self.assertTrue(list(findings(example)))
        self.assertFalse(list(findings('password=os.environ["POSTGRES_PASSWORD"]')))

    def test_protected_and_nontext_files_fail_closed(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            secret = root / ".env"
            secret.write_text("", encoding="utf-8")
            binary = root / "capture.bin"
            binary.write_bytes(b"\0\xff")
            categories = {item[2] for item in scan_paths([secret, binary], root)}
            self.assertEqual(categories, {"protected-file", "nontext-needs-review"})
