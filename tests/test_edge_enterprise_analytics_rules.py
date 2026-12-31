import unittest
from enterprise.analytics_rules import cancellation_rate, growth_rate, summarize

class EdgeEnterpriseAnalyticsRulesTests(unittest.TestCase):
    def test_zero_denominators_and_empty_summary(self):
        self.assertEqual(cancellation_rate(0, 0), 0.0)
        self.assertEqual(growth_rate(0, 0), 0.0)
        self.assertEqual(summarize([])["count"], 0)
        self.assertIsNone(summarize([])["min"])
