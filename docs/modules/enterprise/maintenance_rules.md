# `enterprise.maintenance_rules`

Source: [`enterprise/maintenance_rules.py`](../../../enterprise/maintenance_rules.py)

Preventive maintenance scheduling and work-order rules.

## Constants

- `FLOW`

## Classes

### `WorkOrderStatus(str, Enum)`

### `ServiceInterval`

Fields:
- `days` (`int | None`)
- `kilometres` (`int | None`)

Methods:
- `due(self, last_date, current_date, last_km, current_km)`

## Functions

- `move_work_order(old, new)`
- `prioritize(severity, vehicle_age_years, days_off_road)`
- `estimate_downtime(labour_hours, parts_wait_days, inspection_days = 1)`
- `maintenance_cost(labour_hours, hourly_rate, parts, outsourced = 0)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
