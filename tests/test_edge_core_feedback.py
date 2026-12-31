import unittest
from core.feedback import Review, average_rating

class EdgeCoreFeedbackTests(unittest.TestCase):
    def test_boundary_ratings_and_unapproved_only(self):
        r_low = Review(1, 1, 1, "Bad", approved=False)
        r_high = Review(2, 1, 5, "Excellent", approved=False)
        self.assertIsNone(average_rating([r_low, r_high], approved_only=True))
        self.assertEqual(average_rating([r_low, r_high], approved_only=False), 3.0)
        with self.assertRaises(ValueError):
            Review(1, 1, 0, "Zero")
