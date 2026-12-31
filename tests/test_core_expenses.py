import unittest
from datetime import date
from decimal import Decimal

from core.expenses import Expense, ExpenseBook, ExpenseCategory


class CoreExpensesTests(unittest.TestCase):
    def test_expense_book_totals_and_removal(self):
        book = ExpenseBook()
        e1 = Expense("EX-1", 1, ExpenseCategory.FUEL, Decimal("1200.50"), date(2027, 1, 5), "Shell")
        e2 = Expense("EX-2", 1, ExpenseCategory.REPAIR, Decimal("3000.00"), date(2027, 1, 10), "AutoCare")
        e3 = Expense("EX-3", 2, ExpenseCategory.TOLL, Decimal("250.00"), date(2027, 2, 1), "NHAI")
        book.add(e1)
        book.add(e2)
        book.add(e3)

        self.assertEqual(book.total(start=date(2027, 1, 1), end=date(2027, 1, 31)), Decimal("4200.50"))
        self.assertEqual(book.total(category=ExpenseCategory.TOLL), Decimal("250.00"))
        self.assertEqual(book.vehicle_cost(1), Decimal("4200.50"))
        self.assertEqual(book.by_category()[ExpenseCategory.FUEL], Decimal("1200.50"))

        book.remove("EX-3", "Duplicate entry")
        self.assertEqual(len(book.entries), 2)
        with self.assertRaises(KeyError):
            book.remove("MISSING", "Not found")

    def test_duplicate_expense_rejected(self):
        book = ExpenseBook()
        exp = Expense("EX-1", 1, ExpenseCategory.CLEANING, Decimal("300"), date(2027, 1, 1), "Sparkle")
        book.add(exp)
        with self.assertRaises(ValueError):
            book.add(exp)


if __name__ == "__main__":
    unittest.main()
