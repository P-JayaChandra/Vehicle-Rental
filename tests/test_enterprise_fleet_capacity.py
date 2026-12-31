import unittest

from enterprise.fleet_capacity import CapacitySnapshot, recommended_fleet_size, shortage


class EnterpriseFleetCapacityTests(unittest.TestCase):
    def test_snapshot_metrics_and_shortage(self):
        snap = CapacitySnapshot(total=20, available=5, reserved=4, rented=7, maintenance=2).validate()
        self.assertEqual(snap.idle, 2)
        self.assertEqual(snap.active, 11)
        self.assertEqual(snap.availability_percent, 25.0)
        self.assertEqual(snap.maintenance_percent, 10.0)
        self.assertEqual(shortage(snap, 8), 3)
        self.assertEqual(shortage(snap, 3), 0)
        self.assertEqual(recommended_fleet_size(15, 0.75), 20)

    def test_invalid_snapshot_raises(self):
        with self.assertRaises(ValueError):
            CapacitySnapshot(total=5, available=3, reserved=2, rented=2, maintenance=0).validate()


if __name__ == "__main__":
    unittest.main()
