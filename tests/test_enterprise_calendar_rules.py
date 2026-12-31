import unittest
from datetime import date

from enterprise.calendar_rules import (
    RentalPeriod,
    business_days,
    due_date,
    late_days,
    month_bounds,
    parse_date,
    split_period,
)


class EnterpriseCalendarRulesTests(unittest.TestCase):
    def test_rental_period_helpers(self):
        p1 = RentalPeriod(date(2027, 1, 4), date(2027, 1, 10))
        p2 = RentalPeriod(date(2027, 1, 10), date(2027, 1, 12))
        self.assertEqual(p1.days, 7)
        self.assertTrue(p1.overlaps(p2))
        self.assertTrue(p1.contains(date(2027, 1, 6)))
        self.assertEqual(len(list(p1.weekdays())), 5)
        self.assertEqual(len(list(p1.weekends())), 2)
        self.assertEqual(len(list(split_period(p1, 3))), 3)

    def test_date_helpers(self):
        self.assertEqual(parse_date("2027-01-15"), date(2027, 1, 15))
        self.assertEqual(parse_date("15/01/2027"), date(2027, 1, 15))
        self.assertEqual(business_days(date(2027, 1, 4), date(2027, 1, 10), holidays=[date(2027, 1, 6)]), 4)
        self.assertEqual(month_bounds(2027, 2), (date(2027, 2, 1), date(2027, 2, 28)))
        self.assertEqual(due_date(date(2027, 1, 1), 3), date(2027, 1, 3))
        self.assertEqual(late_days(date(2027, 1, 3), date(2027, 1, 5)), 2)


if __name__ == "__main__":
    unittest.main()
