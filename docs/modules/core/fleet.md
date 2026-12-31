# `core.fleet`

Source: [`core/fleet.py`](../../../core/fleet.py)

Fleet lifecycle, odometer tracking, and vehicle availability state.

## Classes

### `FleetState(str, Enum)`

### `VehicleRecord`

Fields:
- `vehicle_id` (`int`)
- `registration` (`str`)
- `make` (`str`)
- `model` (`str`)
- `year` (`int`)
- `odometer` (`int`)
- `state` (`FleetState`)
- `history` (`list`)

Methods:
- `__post_init__(self)`
- `transition(self, new_state, actor, reason)`
- `update_odometer(self, reading, recorded_by)`
- `can_be_booked(self)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
