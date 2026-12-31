# `core.availability`

Source: [`core/availability.py`](../../../core/availability.py)

Date-range availability rules. Ranges use [pickup, return) semantics.

## Classes

### `RentalWindow`

Fields:
- `start` (`date`)
- `end` (`date`)
- `status` (`str`)

Methods:
- `__post_init__(self)`

## Functions

- `overlaps(a_start, a_end, b_start, b_end)`
- `is_available(start, end, existing_windows)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
