import unittest
from datetime import date, timedelta

from core.driver import DriverProfile, Verification


class CoreDriverTests(unittest.TestCase):
    def test_driver_eligibility_and_violations(self):
        today = date(2027, 1, 1)
        driver = DriverProfile(
            customer_id=1,
            full_name="Ravi",
            date_of_birth=date(2000, 1, 1),
            licence_number="KA012020001",
            licence_expiry=today + timedelta(days=365),
            categories={"Car"},
        )
        self.assertFalse(driver.eligible("Car", day=today))
        driver.verify("reviewer-1", True, "Looks valid")
        self.assertTrue(driver.eligible("Car", day=today))
        self.assertFalse(driver.eligible("Bike", day=today))

        driver.add_violation(5, "Speeding")
        self.assertFalse(driver.eligible("Car", day=today))

    def test_renew_resets_verification(self):
        driver = DriverProfile(
            customer_id=2,
            full_name="Neha",
            date_of_birth=date(1995, 5, 10),
            licence_number="MH122020002",
            licence_expiry=date.today() + timedelta(days=10),
            categories={"Car"},
        )
        driver.verify("rev", True)
        driver.renew_licence("MH122026002", date.today() + timedelta(days=730))
        self.assertEqual(driver.verification, Verification.PENDING)


if __name__ == "__main__":
    unittest.main()
