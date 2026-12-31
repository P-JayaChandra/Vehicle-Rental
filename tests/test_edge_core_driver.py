import unittest
from datetime import date, timedelta
from core.driver import DriverProfile, Verification

class EdgeCoreDriverTests(unittest.TestCase):
    def test_underage_and_expired_licence_not_eligible(self):
        today = date(2027, 6, 15)
        young = DriverProfile(1, "Kid", date(2007, 6, 16), "DL1", today + timedelta(days=30), {"Car"}, Verification.VERIFIED)
        self.assertEqual(young.age_on(today), 19)
        self.assertFalse(young.eligible("Car", day=today))

        expired = DriverProfile(2, "Old", date(1990, 1, 1), "DL2", today - timedelta(days=1), {"Car"}, Verification.VERIFIED)
        self.assertFalse(expired.eligible("Car", day=today))
