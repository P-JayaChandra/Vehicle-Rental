import unittest
from datetime import date

from enterprise.customer_rules import (
    age_on,
    document_expired,
    mask_identifier,
    normalize_email,
    normalize_phone,
    profile_completeness,
    validate_password,
)


class EnterpriseCustomerRulesTests(unittest.TestCase):
    def test_normalization_and_password(self):
        self.assertEqual(normalize_email(" User@Example.com "), "user@example.com")
        self.assertEqual(normalize_phone("+91 (98765) 43210"), "+919876543210")
        self.assertTrue(validate_password("Strong@1234"))
        with self.assertRaises(ValueError):
            validate_password("weak")

    def test_age_expiry_completeness_and_masking(self):
        self.assertEqual(age_on(date(2000, 6, 15), date(2027, 6, 14)), 26)
        self.assertTrue(document_expired(date(2026, 1, 1), date(2027, 1, 1)))
        comp = profile_completeness({"name": "Asha", "email": "a@b.com"}, ["name", "email", "phone", "dl"])
        self.assertEqual(comp, {"filled": 2, "required": 4, "percent": 50.0})
        self.assertEqual(mask_identifier("ABCD123456", visible=4), "******3456")


if __name__ == "__main__":
    unittest.main()
