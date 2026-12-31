# `core.scheduling`

Source: [`core/scheduling.py`](../../../core/scheduling.py)

Staff shift planning and booking workload allocation.

## Classes

### `Shift`

Fields:
- `staff_id` (`int`)
- `starts_at` (`datetime`)
- `ends_at` (`datetime`)
- `branch_id` (`int`)

Methods:
- `__post_init__(self)`

### `Roster`

Fields:
- `shifts` (`list`)

Methods:
- `assign(self, shift)`
- `remove(self, staff_id, starts_at)`
- `available_staff(self, branch_id, at)`
- `workload(self, staff_id)`
- `branch_schedule(self, branch_id, start, end)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
