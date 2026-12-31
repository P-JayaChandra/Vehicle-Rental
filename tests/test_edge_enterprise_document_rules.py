import unittest
from datetime import date
from enterprise.document_rules import document_number, retention_expiry, safe_extension, validate_file_name

class EdgeEnterpriseDocumentRulesTests(unittest.TestCase):
    def test_invalid_prefixes_and_extensions(self):
        with self.assertRaises(ValueError):
            document_number("a", 2027, 1)
        with self.assertRaises(ValueError):
            retention_expiry(date(2027, 1, 1), -1)
        with self.assertRaises(ValueError):
            validate_file_name("..")
        with self.assertRaises(ValueError):
            safe_extension("noext", ["pdf"])
