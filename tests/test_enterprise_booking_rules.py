import unittest
from datetime import date, timedelta

from enterprise.booking_rules import (
    BookingStatus,
    booking_reference,
    calculate_late_fee,
    cancellation_refund,
    eligible_driver,
    extension_total,
    transition,
    validate_period,
)


class EnterpriseBookingRulesTests(unittest.TestCase):
    def test_transitions_and_period(self):
        self.assertEqual(transition(BookingStatus.PENDING, BookingStatus.CONFIRMED), BookingStatus.CONFIRMED)
        self.assertEqual(transition("confirmed", "active"), BookingStatus.ACTIVE)
        with self.assertRaises(ValueError):
            transition(BookingStatus.CANCELLED, BookingStatus.CONFIRMED)

        today = date(2027, 1, 1)
        self.assertEqual(validate_period(today, today + timedelta(days=2), today), 3)
        with self.assertRaises(ValueError):
            validate_period(today - timedelta(days=1), today, today)

    def test_refund_extension_late_fee_and_reference(self):
        self.assertEqual(cancellation_refund(1000, 10), 1000.0)
        self.assertEqual(cancellation_refund(1000, 4), 750.0)
        self.assertEqual(cancellation_refund(1000, 1), 500.0)
        self.assertEqual(cancellation_refund(1000, 0), 0.0)
        self.assertEqual(extension_total(500, 2, 100), 1100)
        self.assertEqual(calculate_late_fee(1000, 2), 3000.0)
        self.assertTrue(eligible_driver(25, 3))
        self.assertFalse(eligible_driver(19, 1))
        self.assertEqual(booking_reference(42, 2027), "VLR-2027-0000042")


if __name__ == "__main__":
    unittest.main()
