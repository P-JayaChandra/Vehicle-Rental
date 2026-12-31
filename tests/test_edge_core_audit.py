import json
import tempfile
import unittest
from pathlib import Path
from core.audit import write_event

class EdgeCoreAuditTests(unittest.TestCase):
    def test_defaults_and_non_serializable_details(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "nested" / "dir" / "audit.jsonl"
            rec = write_event("sys.check", details={"obj": object()}, path=p)
            self.assertIsNone(rec["actor_id"])
            line = json.loads(p.read_text(encoding="utf-8").strip())
            self.assertEqual(line["event"], "sys.check")
            self.assertIn("object", line["details"]["obj"])
