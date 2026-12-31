import unittest
from decimal import Decimal
from core.loyalty import LoyaltyAccount, Tier

class EdgeCoreLoyaltyTests(unittest.TestCase):
    def test_platinum_tier_multiplier_uses_int(self):
        acct = LoyaltyAccount(customer_id=1, points=10000, lifetime_points=10000)
        self.assertEqual(acct.tier(), Tier.PLATINUM)
        self.assertEqual(acct.earn(Decimal("500"), booking_id=99), 10)

    def test_non_positive_earn_rejected(self):
        acct = LoyaltyAccount(customer_id=2)
        with self.assertRaises(ValueError):
            acct.earn(Decimal("0"), booking_id=1)
        with self.assertRaises(ValueError):
            acct.earn(Decimal("-100"), booking_id=2)
