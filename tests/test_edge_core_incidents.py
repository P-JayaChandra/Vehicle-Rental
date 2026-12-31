import unittest
from core.incidents import Incident, IncidentStatus

class EdgeCoreIncidentsTests(unittest.TestCase):
    def test_blank_details_and_invalid_transition(self):
        with self.assertRaises(ValueError):
            Incident("", 1, 1, "Dent", "Desc")
        inc = Incident("INC-9", 1, 1, "Dent", "Minor")
        with self.assertRaises(ValueError):
            inc.transition(IncidentStatus.RESOLVED, "ops", "Skip investigating")
        with self.assertRaises(ValueError):
            inc.transition(IncidentStatus.INVESTIGATING, "ops", "  ")
