import unittest
from datetime import date
from decimal import Decimal
from core.insurance import InsurancePolicy, PolicyState, coverage_for_rental

class EdgeCoreInsuranceTests(unittest.TestCase):
    def test_deductible_exceeds_coverage_rejected(self):
        p = InsurancePolicy("P1", 1, "Acme", Decimal("1000"), Decimal("2000"), date(2027, 1, 1), date(2027, 12, 31))
        with self.assertRaises(ValueError):
            p.validate()

    def test_claim_below_deductible_and_outside_period(self):
        p = InsurancePolicy("P2", 1, "Acme", Decimal("10000"), Decimal("2000"), date(2027, 1, 1), date(2027, 12, 31))
        p.activate(date(2027, 6, 1))
        self.assertFalse(coverage_for_rental(p, date(2026, 12, 31), date(2027, 1, 2)))
        res = p.record_claim(Decimal("1500"))
        self.assertEqual(res["approved"], Decimal("0"))
        self.assertEqual(res["customer_excess"], Decimal("1500"))
        self.assertEqual(p.state, PolicyState.CLAIMED)
