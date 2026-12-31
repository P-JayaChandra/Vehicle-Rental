import unittest
from datetime import date
from enterprise.customer_rules import age_on, mask_identifier, normalize_phone, profile_completeness

class EdgeEnterpriseCustomerRulesTests(unittest.TestCase):
    def test_mask_zero_and_future_dob(self):
        self.assertEqual(mask_identifier("123456", visible=0), "******")
        self.assertEqual(mask_identifier("12", visible=4), "12")
        self.assertEqual(profile_completeness({}, []), {"filled": 0, "required": 0, "percent": 100.0})
        with self.assertRaises(ValueError):
            age_on(date(2030, 1, 1), date(2027, 1, 1))
        with self.assertRaises(ValueError):
            normalize_phone("123")
