import unittest
from enterprise.risk_scoring import review_required, score_customer

class EdgeEnterpriseRiskScoringTests(unittest.TestCase):
    def test_score_cap_and_threshold_validation(self):
        extreme = score_customer({"late_returns": 50, "accidents": 50, "payment_issues": 50, "complaints": 50, "document_gaps": 50})
        self.assertEqual(extreme, {"score": 100.0, "band": "critical"})
        with self.assertRaises(ValueError):
            review_required(105)
