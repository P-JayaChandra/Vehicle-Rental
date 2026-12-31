import unittest

from core.incidents import Incident, IncidentStatus, Severity


class CoreIncidentsTests(unittest.TestCase):
    def test_incident_workflow(self):
        inc = Incident("INC-1", 10, 3, "Scratch", "Minor bumper scratch")
        inc.attach_evidence("s3://bucket/photo.jpg", "photo")
        inc.assign_severity(Severity.MODERATE, "inspector")
        inc.transition(IncidentStatus.INVESTIGATING, "ops", "Reviewing photos")
        inc.transition(IncidentStatus.RESOLVED, "ops", "Polished and closed")
        self.assertEqual(inc.status, IncidentStatus.RESOLVED)
        self.assertEqual(len(inc.evidence), 1)
        self.assertEqual(len(inc.timeline), 4)

    def test_invalid_evidence_and_closed_transition(self):
        inc = Incident("INC-2", 11, 4, "Dent", "Door dent")
        with self.assertRaises(ValueError):
            inc.attach_evidence("file.exe", "executable")
        inc.transition(IncidentStatus.REJECTED, "ops", "Duplicate report")
        with self.assertRaises(ValueError):
            inc.assign_severity(Severity.HIGH, "ops")


if __name__ == "__main__":
    unittest.main()
