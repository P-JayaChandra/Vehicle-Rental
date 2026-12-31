# `core.maintenance`

Source: [`core/maintenance.py`](../../../core/maintenance.py)

Vehicle maintenance scheduling and due-date calculations.

## Classes

### `MaintenanceRecord`

Fields:
- `vehicle_id` (`int`)
- `description` (`str`)
- `due_date` (`date`)
- `completed` (`bool`)

## Functions

- `maintenance_state(record, today = None)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
