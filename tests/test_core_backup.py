import tempfile
import unittest
from pathlib import Path

from core.backup import backup_sqlite, mysql_dump_command


class CoreBackupTests(unittest.TestCase):
    def test_backup_sqlite_copies_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "app.db"
            dst = Path(tmp) / "backups" / "app_backup.db"
            src.write_bytes(b"sqlite-test-bytes")
            result = backup_sqlite(src, dst)
            self.assertEqual(result, dst)
            self.assertEqual(dst.read_bytes(), b"sqlite-test-bytes")

    def test_backup_sqlite_missing_source_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                backup_sqlite(Path(tmp) / "missing.db", Path(tmp) / "out.db")

    def test_mysql_dump_command(self):
        cmd = mysql_dump_command("localhost", "root", "vehicle_rental", "dump.sql")
        self.assertEqual(cmd, ["mysqldump", "--host", "localhost", "--user", "root", "--result-file", "dump.sql", "vehicle_rental"])


if __name__ == "__main__":
    unittest.main()
