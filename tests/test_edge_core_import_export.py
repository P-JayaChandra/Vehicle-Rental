import unittest
from decimal import Decimal
from io import StringIO
from core.import_export import read_vehicle_rows

class EdgeCoreImportExportTests(unittest.TestCase):
    def test_header_only_csv_yields_nothing(self):
        self.assertEqual(list(read_vehicle_rows(StringIO("name,brand,category,daily_rate\n"))), [])

    def test_zero_rate_rejected(self):
        with self.assertRaises(ValueError):
            list(read_vehicle_rows(StringIO("name,brand,category,daily_rate\nX,Y,Car,0\n")))
