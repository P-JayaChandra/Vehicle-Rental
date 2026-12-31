import unittest
from decimal import Decimal

from enterprise.money import Money, add_tax, allocate, amount, apply_discount, non_negative, percentage


class EnterpriseMoneyTests(unittest.TestCase):
    def test_amount_tax_discount_and_allocate(self):
        self.assertEqual(amount("12.345"), Decimal("12.35"))
        self.assertEqual(non_negative("0"), Decimal("0.00"))
        self.assertEqual(percentage("200", 15), Decimal("30.00"))
        self.assertEqual(add_tax("1000", 18)["total"], Decimal("1180.00"))
        self.assertEqual(apply_discount("1000", 10)["payable"], Decimal("900.00"))
        self.assertEqual(allocate("100.00", [1, 1, 1]), [Decimal("33.33"), Decimal("33.33"), Decimal("33.34")])

    def test_money_value_object(self):
        m1 = Money(Decimal("100.5"), "INR")
        m2 = Money(Decimal("49.5"), "INR")
        self.assertEqual((m1 + m2).format(), "INR 150.00")
        self.assertEqual((m1 - m2).value, Decimal("51.00"))
        with self.assertRaises(TypeError):
            _ = m1 + Money(Decimal("10"), "USD")


if __name__ == "__main__":
    unittest.main()
