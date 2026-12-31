import unittest
from core.pagination import page_args, paginate

class EdgeCorePaginationTests(unittest.TestCase):
    def test_zero_and_none_values_clamped(self):
        self.assertEqual(page_args(None, None, default=10), (1, 10))
        self.assertEqual(page_args(0, 0, default=10), (1, 1))
        self.assertEqual(paginate([], 1, 10), [])
