import unittest
from datetime import datetime

from enterprise.service_quality import (
    escalation_level,
    nps_score,
    resolution_hours,
    response_minutes,
    satisfaction_score,
    sla_met,
)


class EnterpriseServiceQualityTests(unittest.TestCase):
    def test_sla_and_response_metrics(self):
        opened = datetime(2027, 1, 1, 9, 0)
        responded = datetime(2027, 1, 1, 9, 30)
        resolved = datetime(2027, 1, 1, 13, 0)
        self.assertEqual(response_minutes(opened, responded), 30.0)
        self.assertEqual(resolution_hours(opened, resolved), 4.0)
        self.assertTrue(sla_met(opened, resolved, limit_hours=2, paused_hours=2))
        self.assertEqual(escalation_level(2, "urgent"), "escalate")
        self.assertEqual(escalation_level(1, "high"), "within_sla")

    def test_csat_and_nps(self):
        self.assertEqual(satisfaction_score([5, 4, 3]), 4.0)
        self.assertEqual(nps_score(60, 20, 100), 40.0)
        with self.assertRaises(ValueError):
            satisfaction_score([6])


if __name__ == "__main__":
    unittest.main()
