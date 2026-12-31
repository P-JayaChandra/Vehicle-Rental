import unittest
from datetime import date
from decimal import Decimal
from core.discounts import Coupon, apply_coupon

class EdgeCoreDiscountsTests(unittest.TestCase):
    def test_inactive_expired_and_minimum_spend(self):
        today = date(2027, 6, 1)
        inactive = Coupon("OFF10", Decimal("10"), date(2027, 12, 31), active=False)
        expired = Coupon("OLD", Decimal("10"), date(2027, 5, 31))
        min_spend = Coupon("BIG", Decimal("10"), date(2027, 12, 31), minimum_spend=Decimal("2000"))
        with self.assertRaises(ValueError):
            apply_coupon(inactive, 1000, today)
        with self.assertRaises(ValueError):
            apply_coupon(expired, 1000, today)
        with self.assertRaises(ValueError):
            apply_coupon(min_spend, 1000, today)
