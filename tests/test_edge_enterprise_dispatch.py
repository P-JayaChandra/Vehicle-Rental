import unittest
from datetime import datetime
from enterprise.dispatch import DispatchJob, available_slot

class EdgeEnterpriseDispatchTests(unittest.TestCase):
    def test_slot_fits_before_first_job_and_validation(self):
        j1 = DispatchJob(1, 5, datetime(2027, 1, 1, 12, 0), 60)
        self.assertEqual(available_slot([j1], 5, datetime(2027, 1, 1, 9, 0), 60), datetime(2027, 1, 1, 9, 0))
        with self.assertRaises(ValueError):
            DispatchJob(0, 5, datetime(2027, 1, 1, 9, 0), 30).validate()
        with self.assertRaises(ValueError):
            available_slot([], 5, datetime(2027, 1, 1, 9, 0), 0)
