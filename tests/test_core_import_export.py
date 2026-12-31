import unittest
from decimal import Decimal
from io import StringIO

from core.import_export import read_vehicle_rows


class CoreImportExportTests(unittest.TestCase):
    def test_read_valid_vehicle_rows(self):
        csv_data = "name,brand,category,daily_rate\nSwift,Suzuki,Car,1500\nPulsar,Bajaj,Bike,600.50\n"
        rows = list(read_vehicle_rows(StringIO(csv_data)))
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["daily_rate"], Decimal("1500"))
        self.assertEqual(rows[1]["category"], "Bike")

    def test_missing_columns_raises(self):
        with self.assertRaises(ValueError):
            list(read_vehicle_rows(StringIO("name,brand\nSwift,Suzuki\n")))

    def test_invalid_category_and_rate_raise(self):
        with self.assertRaises(ValueError):
            list(read_vehicle_rows(StringIO("name,brand,category,daily_rate\nBus,Volvo,Bus,5000\n")))
        with self.assertRaises(ValueError):
            list(read_vehicle_rows(StringIO("name,brand,category,daily_rate\nSwift,Suzuki,Car,-10\n")))


if __name__ == "__main__":
    unittest.main()
