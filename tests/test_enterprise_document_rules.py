import unittest
from datetime import date

from enterprise.document_rules import (
    document_number,
    retention_expiry,
    safe_extension,
    should_archive,
    validate_file_name,
)


class EnterpriseDocumentRulesTests(unittest.TestCase):
    def test_numbering_and_retention(self):
        self.assertEqual(document_number("INV", 2027, 12), "INV-2027-000012")
        self.assertEqual(retention_expiry(date(2024, 2, 29), 1), date(2025, 2, 28))
        self.assertTrue(should_archive(date(2026, 1, 1), date(2027, 1, 1), 365))
        self.assertFalse(should_archive(date(2026, 6, 1), date(2027, 1, 1), 365))

    def test_file_name_and_extension_validation(self):
        self.assertEqual(validate_file_name("report.pdf"), "report.pdf")
        with self.assertRaises(ValueError):
            validate_file_name("../secret.txt")
        self.assertEqual(safe_extension("license.PNG", ["jpg", ".png"]), "png")
        with self.assertRaises(ValueError):
            safe_extension("malware.exe", ["pdf", "png"])


if __name__ == "__main__":
    unittest.main()
