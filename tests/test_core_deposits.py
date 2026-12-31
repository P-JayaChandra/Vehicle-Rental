import unittest
from decimal import Decimal

from core.deposits import Deposit, DepositState


class CoreDepositsTests(unittest.TestCase):
    def test_deduct_and_refund_remaining(self):
        dep = Deposit(booking_id=5, held_amount=Decimal("2000"))
        self.assertEqual(dep.deduct("450", "Fuel shortage", "photo-1"), Decimal("1550.00"))
        self.assertEqual(dep.state, DepositState.PARTIAL)
        refunded = dep.refund()
        self.assertEqual(refunded, Decimal("1550.00"))
        self.assertEqual(dep.state, DepositState.REFUNDED)
        self.assertEqual(dep.available(), Decimal("0.00"))

    def test_forfeit_closes_deposit(self):
        dep = Deposit(booking_id=6, held_amount=Decimal("1000"))
        self.assertEqual(dep.forfeit("Severe damage"), Decimal("1000.00"))
        self.assertEqual(dep.state, DepositState.FORFEITED)
        with self.assertRaises(ValueError):
            dep.refund()

    def test_invalid_deposit_and_deduction(self):
        with self.assertRaises(ValueError):
            Deposit(booking_id=1, held_amount=Decimal("0"))
        dep = Deposit(booking_id=2, held_amount=Decimal("500"))
        with self.assertRaises(ValueError):
            dep.deduct("600", "Excess")


if __name__ == "__main__":
    unittest.main()
