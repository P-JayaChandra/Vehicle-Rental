# `enterprise.dispatch`

Source: [`enterprise/dispatch.py`](../../../enterprise/dispatch.py)

Pickup and drop-off dispatch planning.

## Classes

### `DispatchJob`

Fields:
- `booking_id` (`int`)
- `vehicle_id` (`int`)
- `scheduled_at` (`datetime`)
- `duration_minutes` (`int`)
- `priority` (`int`)

Methods:
- `validate(self)`
- `finish_at(self)`

## Functions

- `overlaps(a: DispatchJob, b: DispatchJob)`
- `order_jobs(jobs)`
- `available_slot(jobs, vehicle_id, start, duration_minutes)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
