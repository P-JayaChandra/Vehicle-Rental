import unittest
from datetime import date
from core.validators import normalize_email, positive_decimal, rental_dates, validate_phone

class EdgeCoreValidatorsTests(unittest.TestCase):
    def test_phone_and_date_boundaries(self):
        self.assertEqual(validate_phone("+91 98765-43210"), "+91 98765-43210")
        with self.assertRaises(ValueError):
            validate_phone("abc")
        with self.assertRaises(ValueError):
            normalize_email("not-an-email")
        with self.assertRaises(ValueError):
            positive_decimal("NaN")
        today = date(2027, 1, 1)
        with self.assertRaises(ValueError):
            rental_dates("2027-01-01", "2027-04-02", today=today)
