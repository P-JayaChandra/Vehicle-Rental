import unittest
from datetime import date, timedelta
from core.maintenance import MaintenanceRecord, maintenance_state

class EdgeCoreMaintenanceTests(unittest.TestCase):
    def test_completed_due_soon_and_scheduled(self):
        today = date(2027, 3, 1)
        self.assertEqual(maintenance_state(MaintenanceRecord(1, "Oil", today - timedelta(days=5), completed=True), today), "Completed")
        self.assertEqual(maintenance_state(MaintenanceRecord(1, "Oil", today + timedelta(days=7)), today), "Due soon")
        self.assertEqual(maintenance_state(MaintenanceRecord(1, "Oil", today + timedelta(days=8)), today), "Scheduled")
