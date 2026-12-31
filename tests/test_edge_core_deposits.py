import unittest
from decimal import Decimal
from core.deposits import Deposit, DepositState

class EdgeCoreDepositsTests(unittest.TestCase):
    def test_partial_refund_keeps_state_partial(self):
        d = Deposit(booking_id=9, held_amount="1000")
        self.assertEqual(d.refund("400"), Decimal("400.00"))
        self.assertEqual(d.state, DepositState.PARTIAL)
        self.assertEqual(d.available(), Decimal("600.00"))

    def test_blank_category_and_reason_rejected(self):
        d = Deposit(booking_id=10, held_amount="500")
        with self.assertRaises(ValueError):
            d.deduct("50", "   ")
        with self.assertRaises(ValueError):
            d.forfeit("  ")
