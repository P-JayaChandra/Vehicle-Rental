import unittest
from datetime import date
from decimal import Decimal
from core.pricing import calculate_price, money

class EdgeCorePricingTests(unittest.TestCase):
    def test_bike_deposit_and_invalid_inputs(self):
        p = calculate_price(500, date(2027, 1, 1), date(2027, 1, 3), category="Bike", discount_percent=0, tax_percent=0)
        self.assertEqual(p.deposit, Decimal("500.00"))
        self.assertEqual(p.total, Decimal("1500.00"))
        self.assertEqual(money("10.005"), Decimal("10.01"))
        with self.assertRaises(ValueError):
            calculate_price(0, date(2027, 1, 1), date(2027, 1, 2))
        with self.assertRaises(ValueError):
            calculate_price(500, date(2027, 1, 1), date(2027, 1, 2), discount_percent=101)
