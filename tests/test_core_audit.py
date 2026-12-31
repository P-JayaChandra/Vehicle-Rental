import json
import tempfile
import unittest
from pathlib import Path

from core.audit import write_event


class CoreAuditTests(unittest.TestCase):
    def test_write_event_appends_jsonl(self):
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "logs" / "audit.jsonl"
            first = write_event("booking.created", actor_id=1, entity_type="booking", entity_id=10, details={"days": 3}, path=log_path)
            write_event("booking.paid", actor_id=1, entity_type="booking", entity_id=10, path=log_path)

            lines = log_path.read_text(encoding="utf-8").strip().splitlines()
            self.assertEqual(len(lines), 2)
            parsed = json.loads(lines[0])
            self.assertEqual(parsed["event"], first["event"])
            self.assertEqual(parsed["details"]["days"], 3)
            self.assertIn("timestamp", parsed)


if __name__ == "__main__":
    unittest.main()
