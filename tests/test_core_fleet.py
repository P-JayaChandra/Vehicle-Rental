import unittest

from core.fleet import FleetState, VehicleRecord


class CoreFleetTests(unittest.TestCase):
    def test_valid_transitions_and_odometer(self):
        rec = VehicleRecord(1, "ka01ab1234", "Hyundai", "i20", 2024, odometer=1000)
        self.assertEqual(rec.registration, "KA01AB1234")
        self.assertTrue(rec.can_be_booked())
        rec.transition(FleetState.RESERVED, "ops", "Booked")
        self.assertFalse(rec.can_be_booked())
        rec.transition(FleetState.RENTED, "ops", "Picked up")
        rec.update_odometer(1450, "ops")
        self.assertEqual(rec.odometer, 1450)
        rec.transition(FleetState.AVAILABLE, "ops", "Returned clean")
        self.assertTrue(rec.can_be_booked())

    def test_invalid_transition_and_odometer_checks(self):
        rec = VehicleRecord(2, "MH12CD5678", "Honda", "City", 2023, odometer=5000)
        with self.assertRaises(ValueError):
            rec.transition(FleetState.RENTED, "ops", "Skip reserve")
        with self.assertRaises(ValueError):
            rec.update_odometer(4000, "ops")
        with self.assertRaises(ValueError):
            rec.update_odometer(12000, "ops")


if __name__ == "__main__":
    unittest.main()
