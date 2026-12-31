import unittest
from datetime import date
from enterprise.maintenance_rules import ServiceInterval, estimate_downtime, maintenance_cost, prioritize

class EdgeEnterpriseMaintenanceRulesTests(unittest.TestCase):
    def test_date_only_interval_and_invalid_severity(self):
        interval = ServiceInterval(days=30, kilometres=None)
        self.assertTrue(interval.due(date(2027, 1, 1), date(2027, 2, 1), 0, 0))
        with self.assertRaises(ValueError):
            prioritize("unknown", 1, 1)
        with self.assertRaises(ValueError):
            estimate_downtime(-1, 0)
        with self.assertRaises(ValueError):
            maintenance_cost(1, 100, -5)
