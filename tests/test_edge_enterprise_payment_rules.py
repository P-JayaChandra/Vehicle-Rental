import unittest
from decimal import Decimal
from enterprise.payment_rules import ledger_balance, reconcile, split_payment

class EdgeEnterprisePaymentRulesTests(unittest.TestCase):
    def test_overpayment_and_invalid_ledger_entries(self):
        res = reconcile("100.00", "105.00")
        self.assertFalse(res["matched"])
        self.assertEqual(res["direction"], "over")
        with self.assertRaises(ValueError):
            ledger_balance([{"debit": 10, "credit": 5}])
        with self.assertRaises(ValueError):
            split_payment(100, [])
        self.assertEqual(ledger_balance([]), Decimal("0"))
