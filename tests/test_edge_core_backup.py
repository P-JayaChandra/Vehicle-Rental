import tempfile
import unittest
from pathlib import Path
from core.backup import backup_sqlite, mysql_dump_command

class EdgeCoreBackupTests(unittest.TestCase):
    def test_creates_parent_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "src.db"
            src.write_bytes(b"abc123")
            dst = Path(tmp) / "a" / "b" / "c" / "bak.db"
            backup_sqlite(src, dst)
            self.assertTrue(dst.exists())
            self.assertEqual(dst.read_bytes(), b"abc123")

    def test_mysql_dump_command_accepts_path_object(self):
        cmd = mysql_dump_command("db.local", "appuser", "velora", Path("out.sql"))
        self.assertEqual(cmd[-2], "out.sql")
