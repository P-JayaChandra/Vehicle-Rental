import unittest
from datetime import date, timedelta

from core.compliance import CheckState, ComplianceCheck, ComplianceRegister


class CoreComplianceTests(unittest.TestCase):
    def test_pass_requires_evidence(self):
        check = ComplianceCheck("INS-1", "Insurance check", date.today(), "ops")
        with self.assertRaises(ValueError):
            check.complete(CheckState.PASS, "admin", "Verified")
        check.attach("DOC-01", "Uploaded policy PDF")
        check.complete(CheckState.PASS, "admin", "Verified policy")
        self.assertEqual(check.state, CheckState.PASS)

    def test_register_overdue_score_and_summary(self):
        reg = ComplianceRegister()
        c1 = ComplianceCheck("C1", "Overdue check", date.today() - timedelta(days=2), "ops")
        c2 = ComplianceCheck("C2", "Passed check", date.today() + timedelta(days=5), "ops")
        c2.attach("REF-1", "Proof")
        c2.complete(CheckState.PASS, "lead", "Approved")
        reg.add(c1)
        reg.add(c2)
        with self.assertRaises(ValueError):
            reg.add(c1)
        self.assertEqual(len(reg.overdue()), 1)
        self.assertEqual(reg.score(), 50.0)
        self.assertEqual(reg.summary()["pass"], 1)
        self.assertEqual(reg.summary()["open"], 1)


if __name__ == "__main__":
    unittest.main()
