import unittest
from datetime import datetime
from decimal import Decimal
from types import SimpleNamespace

from core.analytics import (
    booking_status_counts,
    dashboard_summary,
    revenue_by_month,
    vehicle_popularity,
)


class CoreAnalyticsTests(unittest.TestCase):
    def setUp(self):
        v1 = SimpleNamespace(name="City Sedan")
        v2 = SimpleNamespace(name="Royal Bike")
        self.bookings = [
            SimpleNamespace(status="Confirmed", payment_status="Paid", rental_total=Decimal("3000.00"), created_at=datetime(2027, 1, 10), vehicle=v1),
            SimpleNamespace(status="Completed", payment_status="Paid", rental_total=Decimal("1500.00"), created_at=datetime(2027, 1, 20), vehicle=v1),
            SimpleNamespace(status="Pending", payment_status="Unpaid", rental_total=Decimal("800.00"), created_at=datetime(2027, 2, 1), vehicle=v2),
            SimpleNamespace(status=None, payment_status="Paid", rental_total=Decimal("500.00"), created_at=datetime(2027, 2, 5), vehicle=v2),
        ]

    def test_booking_status_counts(self):
        counts = booking_status_counts(self.bookings)
        self.assertEqual(counts, {"Confirmed": 1, "Completed": 1, "Pending": 1, "Unknown": 1})

    def test_revenue_by_month_only_counts_paid(self):
        monthly = revenue_by_month(self.bookings)
        self.assertEqual(monthly, {"2027-01": Decimal("4500.00"), "2027-02": Decimal("500.00")})

    def test_vehicle_popularity_sorted(self):
        self.assertEqual(vehicle_popularity(self.bookings), [("City Sedan", 2), ("Royal Bike", 2)])

    def test_dashboard_summary(self):
        summary = dashboard_summary([1, 2], [1, 2, 3], self.bookings)
        self.assertEqual(summary["users"], 2)
        self.assertEqual(summary["vehicles"], 3)
        self.assertEqual(summary["bookings"], 4)
        self.assertEqual(summary["paid_revenue"], Decimal("5000.00"))


if __name__ == "__main__":
    unittest.main()
