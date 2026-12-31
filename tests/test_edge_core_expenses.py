import unittest
from datetime import date
from decimal import Decimal
from core.expenses import Expense, ExpenseBook, ExpenseCategory

class EdgeCoreExpensesTests(unittest.TestCase):
    def test_validation_and_empty_by_category(self):
        with self.assertRaises(ValueError):
            Expense("E1", 1, ExpenseCategory.FUEL, Decimal("0"), date(2027, 1, 1), "Vendor")
        with self.assertRaises(ValueError):
            Expense("E2", 1, ExpenseCategory.FUEL, Decimal("10"), date(2027, 1, 1), "  ")
        book = ExpenseBook()
        self.assertEqual(sum(book.by_category().values(), Decimal("0")), Decimal("0"))
        with self.assertRaises(ValueError):
            book.remove("E1", " ")
