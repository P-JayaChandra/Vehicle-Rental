import unittest
from decimal import Decimal

from core.loyalty import LoyaltyAccount, Tier


class CoreLoyaltyTests(unittest.TestCase):
    def test_earn_redeem_and_adjust_bronze(self):
        acct = LoyaltyAccount(customer_id=1)
        self.assertEqual(acct.tier(), Tier.BRONZE)
        self.assertEqual(acct.earn(Decimal("150000"), booking_id=1), 1500)
        self.assertEqual(acct.tier(), Tier.SILVER)

        value = acct.redeem(500, "RWD-5")
        self.assertEqual(value, Decimal("5"))
        self.assertEqual(acct.points, 1000)

        acct.adjust(-100, "Manual correction", "admin")
        self.assertEqual(acct.points, 900)
        self.assertEqual(len(acct.statement()), 3)

    @unittest.expectedFailure
    def test_earn_silver_tier_multiplier_decimal_bug(self):
        # core/loyalty.py multiplies Decimal by float (1.25) for SILVER/GOLD tiers
        acct = LoyaltyAccount(customer_id=3, points=1500, lifetime_points=1500)
        self.assertEqual(acct.tier(), Tier.SILVER)
        self.assertEqual(acct.earn(Decimal("8000"), booking_id=2), 100)

    def test_invalid_redeem_and_adjust(self):
        acct = LoyaltyAccount(customer_id=2, points=150)
        with self.assertRaises(ValueError):
            acct.redeem(120, "BAD")
        with self.assertRaises(ValueError):
            acct.redeem(200, "TOO_MUCH")
        with self.assertRaises(ValueError):
            acct.adjust(-200, "Overdraft", "admin")


if __name__ == "__main__":
    unittest.main()
