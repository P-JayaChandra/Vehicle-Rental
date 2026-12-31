import unittest
from datetime import date
from enterprise.calendar_rules import RentalPeriod, due_date, late_days, month_bounds, parse_date

class EdgeEnterpriseCalendarRulesTests(unittest.TestCase):
    def test_december_bounds_and_invalid_inputs(self):
        self.assertEqual(month_bounds(2027, 12), (date(2027, 12, 1), date(2027, 12, 31)))
        with self.assertRaises(ValueError):
            month_bounds(2027, 13)
        with self.assertRaises(ValueError):
            parse_date("2027.01.01")
        with self.assertRaises(ValueError):
            due_date(date(2027, 1, 1), 0)
        self.assertEqual(late_days(date(2027, 1, 5), date(2027, 1, 3)), 0)
        with self.assertRaises(ValueError):
            RentalPeriod(date(2027, 1, 5), date(2027, 1, 1))
