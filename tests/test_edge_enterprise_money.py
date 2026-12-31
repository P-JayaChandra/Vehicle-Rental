import unittest
from decimal import Decimal
from enterprise.money import Money, allocate, amount, apply_discount

class EdgeEnterpriseMoneyTests(unittest.TestCase):
    def test_invalid_currency_discount_and_allocation(self):
        with self.assertRaises(ValueError):
            Money(Decimal("10"), "IN")
        with self.assertRaises(ValueError):
            amount("Infinity")
        with self.assertRaises(ValueError):
            apply_discount(100, 105)
        with self.assertRaises(ValueError):
            allocate(100, [0, 0])
