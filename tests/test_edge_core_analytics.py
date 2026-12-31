import unittest
from decimal import Decimal
from types import SimpleNamespace
from core.analytics import booking_status_counts, dashboard_summary, revenue_by_month, vehicle_popularity

class EdgeCoreAnalyticsTests(unittest.TestCase):
    def test_empty_inputs(self):
        self.assertEqual(booking_status_counts([]), {})
        self.assertEqual(revenue_by_month([]), {})
        self.assertEqual(vehicle_popularity([]), [])
        self.assertEqual(dashboard_summary([], [], [])["paid_revenue"], Decimal("0"))

    def test_ignores_bookings_without_vehicle(self):
        b = SimpleNamespace(status="Pending", payment_status="Unpaid", rental_total=100, vehicle=None)
        self.assertEqual(vehicle_popularity([b]), [])
