import unittest
from datetime import datetime
from core.scheduling import Roster, Shift

class EdgeCoreSchedulingTests(unittest.TestCase):
    def test_adjacent_shifts_allowed_and_other_branch_ignored(self):
        r = Roster()
        r.assign(Shift(1, datetime(2027, 1, 1, 8, 0), datetime(2027, 1, 1, 12, 0), 1))
        r.assign(Shift(1, datetime(2027, 1, 1, 12, 0), datetime(2027, 1, 1, 16, 0), 1))
        self.assertEqual(r.workload(1), 8.0)
        self.assertEqual(r.branch_schedule(2, datetime(2027, 1, 1, 0, 0), datetime(2027, 1, 2, 0, 0)), [])
        self.assertEqual(r.remove(99, datetime(2027, 1, 1, 8, 0)), 0)
