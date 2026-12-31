import unittest

from core.locations import GeoPoint, RentalLocation, validate_route_stops


class CoreLocationsTests(unittest.TestCase):
    def test_geopoint_distance_and_validation(self):
        p1 = GeoPoint(12.9716, 77.5946)
        p2 = GeoPoint(12.9352, 77.6245)
        self.assertAlmostEqual(p1.distance_km(p1), 0.0, places=5)
        self.assertGreater(p1.distance_km(p2), 4.0)
        with self.assertRaises(ValueError):
            GeoPoint(95, 0)

    def test_location_support_nearby_and_route(self):
        hub = GeoPoint(12.9716, 77.5946)
        near = GeoPoint(12.9750, 77.6000)
        far = GeoPoint(28.6139, 77.2090)
        loc1 = RentalLocation(1, "Central", "MG Road", hub, service_radius_km=10)
        loc2 = RentalLocation(2, "Delhi", "CP", far, service_radius_km=10)
        loc1.add_vehicle(42)
        self.assertIn(42, loc1.vehicle_ids)
        self.assertTrue(loc1.supports(near))
        self.assertFalse(loc1.supports(far))
        self.assertEqual(loc1.nearby([loc1, loc2], near), [loc1])
        self.assertGreater(validate_route_stops([hub, near]), 0)
        with self.assertRaises(ValueError):
            validate_route_stops([hub])


if __name__ == "__main__":
    unittest.main()
