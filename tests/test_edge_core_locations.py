import unittest
from core.locations import GeoPoint, RentalLocation, validate_route_stops

class EdgeCoreLocationsTests(unittest.TestCase):
    def test_inactive_location_and_route_limit(self):
        p1 = GeoPoint(12.9716, 77.5946)
        p2 = GeoPoint(28.6139, 77.2090)
        loc = RentalLocation(1, "Closed", "Addr", p1, active=False)
        self.assertFalse(loc.supports(p1))
        with self.assertRaises(ValueError):
            loc.add_vehicle(1)
        loc.remove_vehicle(999)
        with self.assertRaises(ValueError):
            validate_route_stops([p1, p2], max_distance_km=500)
