import unittest
from datetime import date
from decimal import Decimal
from core.invoices import Invoice

class EdgeCoreInvoicesTests(unittest.TestCase):
    def test_cannot_issue_empty_or_void_paid_invoice(self):
        inv = Invoice("INV-10", 1, 1, date(2027, 1, 1))
        with self.assertRaises(ValueError):
            inv.issue()
        inv.add_line("Rental", 1, "100", taxable=False)
        inv.issue()
        inv.record_payment("50", "PART-1")
        with self.assertRaises(ValueError):
            inv.void("Mistake")
        with self.assertRaises(ValueError):
            inv.record_payment("60", "OVERPAY")
