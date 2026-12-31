import unittest
from enterprise.vehicle_rules import VehicleCategory, VehicleSpec, fuel_efficiency, service_due, vehicle_age

class EdgeEnterpriseVehicleRulesTests(unittest.TestCase):
    def test_invalid_spec_and_mileage(self):
        with self.assertRaises(ValueError):
            VehicleSpec("BAD", VehicleCategory.SEDAN, 5, "Petrol", "Manual", 1000).validate()
        with self.assertRaises(ValueError):
            fuel_efficiency(100, 0)
        with self.assertRaises(ValueError):
            service_due(100, 0, interval=0)
        with self.assertRaises(ValueError):
            vehicle_age(2030, 2027)
