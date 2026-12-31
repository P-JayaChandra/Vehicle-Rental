import csv
import unittest
from io import StringIO
from core.csv_reports import bookings_csv, vehicles_csv

class EdgeCoreCsvReportsTests(unittest.TestCase):
    def test_empty_reports_include_headers_only(self):
        b_rows = list(csv.reader(StringIO(bookings_csv([]))))
        v_rows = list(csv.reader(StringIO(vehicles_csv([]))))
        self.assertEqual(len(b_rows), 1)
        self.assertEqual(len(v_rows), 1)
        self.assertEqual(len(b_rows[0]), 10)
        self.assertEqual(len(v_rows[0]), 9)
