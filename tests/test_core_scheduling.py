import unittest
from datetime import datetime

from core.scheduling import Roster, Shift


class CoreSchedulingTests(unittest.TestCase):
    def test_assign_overlap_workload_and_availability(self):
        roster = Roster()
        s1 = Shift(1, datetime(2027, 1, 1, 9, 0), datetime(2027, 1, 1, 13, 0), 10)
        s2 = Shift(2, datetime(2027, 1, 1, 13, 0), datetime(2027, 1, 1, 17, 0), 10)
        roster.assign(s1)
        roster.assign(s2)

        with self.assertRaises(ValueError):
            roster.assign(Shift(1, datetime(2027, 1, 1, 12, 0), datetime(2027, 1, 1, 15, 0), 10))

        self.assertEqual(roster.workload(1), 4.0)
        self.assertEqual(roster.available_staff(10, datetime(2027, 1, 1, 10, 0)), [2])
        self.assertEqual(len(roster.branch_schedule(10, datetime(2027, 1, 1, 8, 0), datetime(2027, 1, 1, 18, 0))), 2)
        self.assertEqual(roster.remove(1, s1.starts_at), 1)

    def test_invalid_shift_raises(self):
        with self.assertRaises(ValueError):
            Shift(1, datetime(2027, 1, 1, 12, 0), datetime(2027, 1, 1, 12, 0), 10)


if __name__ == "__main__":
    unittest.main()
