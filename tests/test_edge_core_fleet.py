import unittest
from core.fleet import FleetState, VehicleRecord

class EdgeCoreFleetTests(unittest.TestCase):
    def test_identity_and_year_validation(self):
        with self.assertRaises(ValueError):
            VehicleRecord(1, "  ", "Make", "Model", 2024)
        with self.assertRaises(ValueError):
            VehicleRecord(1, "KA01", "Make", "Model", 1940)
        with self.assertRaises(ValueError):
            VehicleRecord(1, "KA01", "Make", "Model", 2024, odometer=-5)

    def test_retired_is_terminal(self):
        rec = VehicleRecord(1, "KA01AA1111", "Tata", "Nexon", 2024)
        rec.transition(FleetState.RETIRED, "admin", "Sold")
        with self.assertRaises(ValueError):
            rec.transition(FleetState.AVAILABLE, "admin", "Undo")
