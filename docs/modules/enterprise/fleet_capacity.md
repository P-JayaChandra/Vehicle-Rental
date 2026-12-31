# `enterprise.fleet_capacity`

Source: [`enterprise/fleet_capacity.py`](../../../enterprise/fleet_capacity.py)

Fleet capacity planning helpers.

## Classes

### `CapacitySnapshot`

Fields:
- `total` (`int`)
- `available` (`int`)
- `reserved` (`int`)
- `rented` (`int`)
- `maintenance` (`int`)

Methods:
- `validate(self)`
- `idle(self)`
- `active(self)`
- `availability_percent(self)`
- `maintenance_percent(self)`

## Functions

- `recommended_fleet_size(peak_daily_demand, target_utilization = 0.75)`
- `shortage(snapshot, required)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
