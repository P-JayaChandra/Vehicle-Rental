import unittest
from datetime import date, timedelta
from decimal import Decimal

from core.insurance import InsurancePolicy, PolicyState, coverage_for_rental


class CoreInsuranceTests(unittest.TestCase):
    def setUp(self):
        self.today = date(2027, 3, 1)
        self.policy = InsurancePolicy(
            policy_id="POL-100",
            vehicle_id=1,
            provider="SafeDrive",
            coverage_limit=Decimal("50000"),
            deductible=Decimal("5000"),
            starts_on=self.today - timedelta(days=30),
            ends_on=self.today + timedelta(days=30),
        )

    def test_activate_cover_and_claim(self):
        self.policy.activate(today=self.today)
        self.assertTrue(coverage_for_rental(self.policy, self.today, self.today + timedelta(days=3)))
        result = self.policy.record_claim(Decimal("12000"))
        self.assertEqual(result["approved"], Decimal("7000"))
        self.assertEqual(result["customer_excess"], Decimal("5000"))
        self.assertEqual(self.policy.state, PolicyState.CLAIMED)

    def test_suspend_and_expire(self):
        self.policy.activate(today=self.today)
        self.policy.suspend()
        self.assertEqual(self.policy.state, PolicyState.SUSPENDED)
        self.assertFalse(coverage_for_rental(self.policy, self.today, self.today))
        self.policy.expire(today=self.today + timedelta(days=40))
        self.assertEqual(self.policy.state, PolicyState.EXPIRED)
        self.assertEqual(self.policy.to_dict()["state"], "expired")


if __name__ == "__main__":
    unittest.main()
