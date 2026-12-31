import unittest
from datetime import datetime
from enterprise.service_quality import escalation_level, nps_score, response_minutes, satisfaction_score

class EdgeEnterpriseServiceQualityTests(unittest.TestCase):
    def test_zero_total_and_reversed_timestamps(self):
        self.assertEqual(satisfaction_score([]), 0.0)
        self.assertEqual(nps_score(0, 0, 0), 0.0)
        with self.assertRaises(ValueError):
            response_minutes(datetime(2027, 1, 2), datetime(2027, 1, 1))
        with self.assertRaises(ValueError):
            escalation_level(1, "critical")
