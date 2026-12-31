import unittest
from decimal import Decimal

from enterprise.payment_rules import (
    PaymentState,
    ledger_balance,
    payment_transition,
    reconcile,
    refund_amount,
    split_payment,
)


class EnterprisePaymentRulesTests(unittest.TestCase):
    def test_transitions_and_reconciliation(self):
        self.assertEqual(payment_transition(PaymentState.INITIATED, PaymentState.AUTHORIZED), PaymentState.AUTHORIZED)
        self.assertEqual(payment_transition("authorized", "captured"), PaymentState.CAPTURED)
        with self.assertRaises(ValueError):
            payment_transition("refunded", "captured")
        self.assertTrue(reconcile("100.00", "100.01")["matched"])
        self.assertEqual(reconcile("100.00", "95.00")["direction"], "under")

    def test_refund_ledger_and_split(self):
        self.assertEqual(refund_amount("1000", "250", "100"), Decimal("250"))
        with self.assertRaises(ValueError):
            refund_amount("1000", "950", "100")
        self.assertEqual(ledger_balance([{"debit": 500}, {"credit": 200}]), Decimal("300"))
        self.assertEqual(split_payment("100.00", [1, 1, 1]), [Decimal("33.33"), Decimal("33.33"), Decimal("33.34")])


if __name__ == "__main__":
    unittest.main()
