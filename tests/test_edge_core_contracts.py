import unittest
from core.contracts import Contract, ContractStatus

class EdgeCoreContractsTests(unittest.TestCase):
    def test_cannot_amend_or_close_before_active(self):
        c = Contract("C1", 1, 2, "v1", "terms")
        with self.assertRaises(ValueError):
            c.amend("v2", "new terms", "mgr")
        with self.assertRaises(ValueError):
            c.close("ops", "report")

    def test_cannot_sign_closed_contract(self):
        c = Contract("C2", 1, 2, "v1", "terms", status=ContractStatus.CLOSED)
        with self.assertRaises(ValueError):
            c.sign("customer", "Alice", True, "x" * 16)
