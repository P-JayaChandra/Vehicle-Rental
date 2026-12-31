import unittest
from enterprise.regional_rental_policy_catalog import REGIONAL_POLICY_RECORDS, find_policy, policies_for_region

class EdgeEnterprisePolicyCatalogTests(unittest.TestCase):
    def test_last_record_and_unknown_region(self):
        last = REGIONAL_POLICY_RECORDS[-1]
        self.assertEqual(find_policy(last[1]), last)
        self.assertEqual(policies_for_region("REGION_UNKNOWN"), ())
        self.assertEqual(len(REGIONAL_POLICY_RECORDS), 120000)
