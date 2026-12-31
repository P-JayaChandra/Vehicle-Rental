import unittest

from enterprise.risk_scoring import review_required, score_customer, score_vehicle


class EnterpriseRiskScoringTests(unittest.TestCase):
    def test_customer_and_vehicle_scoring(self):
        low = score_customer({"late_returns": 0, "accidents": 0})
        self.assertEqual(low["band"], "low")
        high = score_customer({"late_returns": 10, "accidents": 10, "payment_issues": 5})
        self.assertEqual(high["band"], "high")
        self.assertTrue(review_required(high["score"], threshold=60))
        self.assertEqual(score_vehicle(age=3, accident_count=1, maintenance_overdue_days=5, odometer=20000), 24.0)

    def test_negative_inputs_raise(self):
        with self.assertRaises(ValueError):
            score_customer({"late_returns": -1})
        with self.assertRaises(ValueError):
            score_vehicle(-1, 0, 0, 0)


if __name__ == "__main__":
    unittest.main()
