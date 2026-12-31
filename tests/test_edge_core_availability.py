import unittest
from datetime import date
from core.availability import RentalWindow, is_available, overlaps

class EdgeCoreAvailabilityTests(unittest.TestCase):
    def test_invalid_window_and_empty_dates(self):
        with self.assertRaises(ValueError):
            RentalWindow(date(2027, 1, 5), date(2027, 1, 5))
        self.assertFalse(is_available(date(2027, 1, 5), date(2027, 1, 4), []))

    def test_cancelled_window_does_not_block(self):
        w = RentalWindow(date(2027, 1, 1), date(2027, 1, 10), status="Cancelled")
        self.assertTrue(is_available(date(2027, 1, 2), date(2027, 1, 4), [w]))
        self.assertFalse(overlaps(date(2027, 1, 1), date(2027, 1, 3), date(2027, 1, 3), date(2027, 1, 5)))
