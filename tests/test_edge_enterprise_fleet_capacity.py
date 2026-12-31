import unittest
from enterprise.fleet_capacity import CapacitySnapshot, recommended_fleet_size, shortage

class EdgeEnterpriseFleetCapacityTests(unittest.TestCase):
    def test_zero_total_snapshot_and_validation(self):
        snap = CapacitySnapshot(0, 0, 0, 0, 0).validate()
        self.assertEqual(snap.availability_percent, 0.0)
        self.assertEqual(snap.maintenance_percent, 0.0)
        self.assertEqual(shortage(snap, 0), 0)
        with self.assertRaises(ValueError):
            recommended_fleet_size(10, 0)
