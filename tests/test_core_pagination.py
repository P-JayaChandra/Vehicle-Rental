import unittest

from core.pagination import page_args, paginate


class CorePaginationTests(unittest.TestCase):
    def test_page_args_sanitizes_values(self):
        self.assertEqual(page_args("2", "10"), (2, 10))
        self.assertEqual(page_args("-5", "999", default=12, maximum=50), (1, 50))
        self.assertEqual(page_args("bad", "bad", default=12), (1, 12))

    def test_paginate_slices_list(self):
        items = list(range(1, 26))
        self.assertEqual(paginate(items, 1, 5), [1, 2, 3, 4, 5])
        self.assertEqual(paginate(items, 5, 5), [21, 22, 23, 24, 25])
        self.assertEqual(paginate(items, 6, 5), [])


if __name__ == "__main__":
    unittest.main()
