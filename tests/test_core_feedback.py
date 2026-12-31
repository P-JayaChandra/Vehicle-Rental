import unittest

from core.feedback import Review, average_rating


class CoreFeedbackTests(unittest.TestCase):
    def test_average_rating_approved_filter(self):
        reviews = [
            Review(1, 10, 5, "Great car", approved=True),
            Review(2, 10, 3, "Decent", approved=True),
            Review(3, 10, 1, "Unmoderated", approved=False),
        ]
        self.assertEqual(average_rating(reviews, approved_only=True), 4.0)
        self.assertEqual(average_rating(reviews, approved_only=False), 3.0)
        self.assertIsNone(average_rating([], approved_only=True))

    def test_invalid_review_raises(self):
        with self.assertRaises(ValueError):
            Review(1, 10, 6, "Too high")
        with self.assertRaises(ValueError):
            Review(1, 10, 4, "x" * 2001)


if __name__ == "__main__":
    unittest.main()
