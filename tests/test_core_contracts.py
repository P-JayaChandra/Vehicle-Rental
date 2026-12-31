import unittest

from core.contracts import Contract, ContractStatus


class CoreContractsTests(unittest.TestCase):
    def test_sign_amend_and_close_flow(self):
        contract = Contract("CTR-1", 101, 7, "v1", "Standard rental terms")
        self.assertEqual(contract.sign("customer", "Alice", True, "a" * 16), ContractStatus.CUSTOMER_SIGNED)
        self.assertEqual(contract.sign("operator", "Bob", True, "b" * 16), ContractStatus.ACTIVE)

        contract.amend("v2", "Updated mileage clause", "Manager")
        self.assertEqual(contract.status, ContractStatus.PREPARED)
        self.assertEqual(len(contract.amendments), 1)

        contract.sign("customer", "Alice", True, "c" * 16)
        contract.sign("operator", "Bob", True, "d" * 16)
        closure = contract.close("Bob", "No damage noted")
        self.assertEqual(contract.status, ContractStatus.CLOSED)
        self.assertEqual(closure["closed_by"], "Bob")

    def test_sign_rejects_short_signature_and_unaccepted(self):
        contract = Contract("CTR-2", 102, 8, "v1", "Terms")
        with self.assertRaises(ValueError):
            contract.sign("customer", "Alice", False, "a" * 16)
        with self.assertRaises(ValueError):
            contract.sign("customer", "Alice", True, "short")


if __name__ == "__main__":
    unittest.main()
