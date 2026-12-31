import unittest
from datetime import date
from enterprise.booking_rules import booking_reference, calculate_late_fee, cancellation_refund, validate_period

class EdgeEnterpriseBookingRulesTests(unittest.TestCase):
    def test_boundaries_and_negative_inputs(self):
        today = date(2027, 1, 1)
        self.assertEqual(validate_period(today, today, today), 1)
        with self.assertRaises(ValueError):
            booking_reference(0, 2027)
        with self.assertRaises(ValueError):
            cancellation_refund(-1, 5)
        self.assertEqual(calculate_late_fee(500, 0), 0.0)
