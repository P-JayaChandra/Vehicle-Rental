import unittest

from enterprise.regional_rental_policy_catalog import (
    REGIONAL_POLICY_RECORDS,
    find_policy,
    policies_for_region,
)


class EnterprisePolicyCatalogTests(unittest.TestCase):
    def test_catalog_loaded_and_lookup(self):
        self.assertGreater(len(REGIONAL_POLICY_RECORDS), 0)
        first = REGIONAL_POLICY_RECORDS[0]
        self.assertEqual(find_policy(first[1]), first)
        self.assertIsNone(find_policy("RENTAL_POLICY_DOES_NOT_EXIST"))

    def test_policies_for_region(self):
        region_id = REGIONAL_POLICY_RECORDS[0][0]
        matches = policies_for_region(region_id)
        self.assertGreater(len(matches), 0)
        self.assertTrue(all(record[0] == region_id for record in matches))


if __name__ == "__main__":
    unittest.main()
