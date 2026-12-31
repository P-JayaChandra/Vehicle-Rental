# `enterprise.vehicle_rules`

Source: [`enterprise/vehicle_rules.py`](../../../enterprise/vehicle_rules.py)

Vehicle catalogue validation and operational rules.

## Classes

### `VehicleStatus(str, Enum)`

### `VehicleCategory(str, Enum)`

### `VehicleSpec`

Fields:
- `registration` (`str`)
- `category` (`VehicleCategory`)
- `seats` (`int`)
- `fuel` (`str`)
- `transmission` (`str`)
- `daily_rate` (`float`)
- `odometer` (`int`)

Methods:
- `validate(self)`

## Functions

- `can_transition(old: VehicleStatus, new: VehicleStatus)`
- `transition(old, new)`
- `fuel_efficiency(distance_km, litres)`
- `service_due(current_km, last_service_km, interval = 5000)`
- `vehicle_age(year, current_year)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
