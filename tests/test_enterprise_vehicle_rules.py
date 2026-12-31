import unittest

from enterprise.vehicle_rules import (
    VehicleCategory,
    VehicleSpec,
    VehicleStatus,
    can_transition,
    fuel_efficiency,
    service_due,
    transition,
    vehicle_age,
)


class EnterpriseVehicleRulesTests(unittest.TestCase):
    def test_spec_validation_and_transitions(self):
        spec = VehicleSpec("KA-01-AB-1234", VehicleCategory.SEDAN, 5, "Petrol", "Automatic", 2500.0, 12000)
        self.assertIs(spec.validate(), spec)
        self.assertTrue(can_transition(VehicleStatus.AVAILABLE, VehicleStatus.RESERVED))
        self.assertEqual(transition("reserved", "rented"), VehicleStatus.RENTED)
        with self.assertRaises(ValueError):
            transition("retired", "available")

    def test_efficiency_service_and_age(self):
        self.assertEqual(fuel_efficiency(300, 20), 15.0)
        self.assertEqual(service_due(10500, 5000, interval=5000), {"due": True, "remaining_km": 0})
        self.assertEqual(vehicle_age(2020, 2027), 7)


if __name__ == "__main__":
    unittest.main()
