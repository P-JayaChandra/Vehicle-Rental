import unittest
from datetime import datetime

from enterprise.dispatch import DispatchJob, available_slot, order_jobs, overlaps


class EnterpriseDispatchTests(unittest.TestCase):
    def test_overlap_order_and_available_slot(self):
        j1 = DispatchJob(1, 10, datetime(2027, 1, 1, 9, 0), 60, priority=1).validate()
        j2 = DispatchJob(2, 10, datetime(2027, 1, 1, 9, 30), 60, priority=5).validate()
        j3 = DispatchJob(3, 11, datetime(2027, 1, 1, 9, 30), 60, priority=1).validate()

        self.assertTrue(overlaps(j1, j2))
        self.assertFalse(overlaps(j1, j3))
        ordered = order_jobs([j1, j2, j3])
        self.assertEqual(ordered[0].booking_id, 2)

        slot = available_slot([j1, j2], 10, datetime(2027, 1, 1, 9, 0), 30)
        self.assertEqual(slot, datetime(2027, 1, 1, 10, 30))


if __name__ == "__main__":
    unittest.main()
