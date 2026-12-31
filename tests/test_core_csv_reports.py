import csv
import unittest
from datetime import date
from decimal import Decimal
from io import StringIO
from types import SimpleNamespace

from core.csv_reports import bookings_csv, vehicles_csv


class CoreCsvReportsTests(unittest.TestCase):
    def test_bookings_csv_output(self):
        booking = SimpleNamespace(
            booking_code="VLR-001",
            customer=SimpleNamespace(name="Asha", email="asha@example.com"),
            vehicle=SimpleNamespace(name="Civic"),
            start_date=date(2027, 1, 1),
            end_date=date(2027, 1, 4),
            days=3,
            total_amount=Decimal("5000.00"),
            status="Confirmed",
            payment_status="Paid",
        )
        rows = list(csv.reader(StringIO(bookings_csv([booking]))))
        self.assertEqual(rows[0][0], "Booking code")
        self.assertEqual(rows[1][0], "VLR-001")
        self.assertEqual(rows[1][2], "asha@example.com")

    def test_vehicles_csv_output(self):
        vehicle = SimpleNamespace(
            id=1, name="Activa", brand="Honda", category="Bike",
            fuel="Petrol", transmission="CVT", seats=2,
            daily_rate=Decimal("450.00"), active=True,
        )
        rows = list(csv.reader(StringIO(vehicles_csv([vehicle]))))
        self.assertEqual(rows[0][0], "ID")
        self.assertEqual(rows[1][1], "Activa")


if __name__ == "__main__":
    unittest.main()
