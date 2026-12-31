# `core.locations`

Source: [`core/locations.py`](../../../core/locations.py)

Branch, pickup-point, and service-area validation.

## Classes

### `GeoPoint`

Fields:
- `latitude` (`float`)
- `longitude` (`float`)

Methods:
- `__post_init__(self)`
- `distance_km(self, other)`

### `RentalLocation`

Fields:
- `location_id` (`int`)
- `name` (`str`)
- `address` (`str`)
- `point` (`GeoPoint`)
- `active` (`bool`)
- `service_radius_km` (`float`)
- `vehicle_ids` (`set`)

Methods:
- `supports(self, point)`
- `add_vehicle(self, vehicle_id)`
- `remove_vehicle(self, vehicle_id)`
- `nearby(self, locations, point, limit = 5)`

## Functions

- `validate_route_stops(stops, max_distance_km = 1000)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
