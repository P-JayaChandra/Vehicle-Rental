import unittest
from core.security import password_policy, safe_local_redirect

class EdgeCoreSecurityTests(unittest.TestCase):
    def test_redirect_and_password_policy_errors(self):
        self.assertIsNone(safe_local_redirect(""))
        self.assertIsNone(safe_local_redirect("relative/path"))
        self.assertEqual(safe_local_redirect("/vehicles?category=Car"), "/vehicles?category=Car")
        self.assertEqual(password_policy("Strong123"), [])
        self.assertEqual(len(password_policy("")), 4)
