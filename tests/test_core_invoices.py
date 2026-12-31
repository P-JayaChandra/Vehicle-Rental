import unittest
from datetime import date
from decimal import Decimal

from core.invoices import Invoice, InvoiceStatus


class CoreInvoicesTests(unittest.TestCase):
    def test_invoice_issue_and_payment_reconciliation(self):
        inv = Invoice("INV-001", 1, 10, date(2027, 1, 1), tax_rate=Decimal("0.18"))
        inv.add_line("Car rental (2 days)", 2, "1000", taxable=True)
        inv.add_line("Refundable deposit", 1, "500", taxable=False)
        self.assertEqual(inv.subtotal(), Decimal("2500.00"))
        self.assertEqual(inv.tax(), Decimal("360.00"))
        self.assertEqual(inv.total(), Decimal("2860.00"))

        inv.issue()
        self.assertEqual(inv.status, InvoiceStatus.ISSUED)
        self.assertEqual(inv.record_payment("1000", "TXN-1"), Decimal("1860.00"))
        self.assertEqual(inv.status, InvoiceStatus.PART_PAID)
        self.assertEqual(inv.record_payment("1860", "TXN-2"), Decimal("0.00"))
        self.assertEqual(inv.status, InvoiceStatus.PAID)

    def test_void_and_immutability_guards(self):
        inv = Invoice("INV-002", 2, 11, date(2027, 1, 2))
        inv.add_line("Bike rental", 1, "500")
        inv.issue()
        with self.assertRaises(ValueError):
            inv.add_line("Late fee", 1, "100")
        inv.void("Cancelled booking")
        self.assertEqual(inv.status, InvoiceStatus.VOID)
        with self.assertRaises(ValueError):
            inv.record_payment("100", "TXN-3")


if __name__ == "__main__":
    unittest.main()
