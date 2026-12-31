import unittest
from datetime import date

from enterprise.maintenance_rules import (
    ServiceInterval,
    WorkOrderStatus,
    estimate_downtime,
    maintenance_cost,
    move_work_order,
    prioritize,
)


class EnterpriseMaintenanceRulesTests(unittest.TestCase):
    def test_work_order_flow_and_intervals(self):
        self.assertEqual(move_work_order(WorkOrderStatus.OPEN, WorkOrderStatus.ASSIGNED), WorkOrderStatus.ASSIGNED)
        self.assertEqual(move_work_order("assigned", "in_progress"), WorkOrderStatus.IN_PROGRESS)
        self.assertEqual(move_work_order("in_progress", "done"), WorkOrderStatus.DONE)
        with self.assertRaises(ValueError):
            move_work_order("done", "open")

        interval = ServiceInterval(days=90, kilometres=5000)
        self.assertTrue(interval.due(date(2027, 1, 1), date(2027, 2, 1), 1000, 6000))
        self.assertFalse(interval.due(date(2027, 1, 1), date(2027, 2, 1), 1000, 2000))

    def test_prioritize_downtime_and_cost(self):
        self.assertEqual(prioritize("high", 5, 3), 68)
        self.assertEqual(estimate_downtime(16, 2, 1), 5.0)
        self.assertEqual(maintenance_cost(4, 500, 1200, 300), 3500)


if __name__ == "__main__":
    unittest.main()
