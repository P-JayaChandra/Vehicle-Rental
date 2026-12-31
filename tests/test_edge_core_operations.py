import unittest
from core.operations import transition_booking

class EdgeCoreOperationsTests(unittest.TestCase):
    def test_unknown_state_and_completed_terminal(self):
        self.assertEqual(transition_booking("Confirmed", "Completed"), "Completed")
        self.assertEqual(transition_booking("Confirmed", "Cancelled"), "Cancelled")
        with self.assertRaises(ValueError):
            transition_booking("Completed", "Cancelled")
        with self.assertRaises(ValueError):
            transition_booking("Unknown", "Confirmed")
