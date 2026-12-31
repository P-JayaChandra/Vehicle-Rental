import unittest
from datetime import date
from core.compliance import CheckState, ComplianceCheck, ComplianceRegister

class EdgeCoreComplianceTests(unittest.TestCase):
    def test_empty_register_score_is_100(self):
        self.assertEqual(ComplianceRegister().score(), 100.0)

    def test_complete_rejects_open_and_blank_notes(self):
        chk = ComplianceCheck("K1", "Title", date(2027, 1, 1), "owner")
        with self.assertRaises(ValueError):
            chk.complete(CheckState.OPEN, "rev", "notes")
        with self.assertRaises(ValueError):
            chk.complete(CheckState.FAIL, "rev", "   ")
        chk.complete(CheckState.WAIVED, "rev", "Accepted risk")
        self.assertEqual(chk.state, CheckState.WAIVED)
