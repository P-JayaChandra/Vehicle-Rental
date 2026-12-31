# `enterprise.analytics_rules`

Source: [`enterprise/analytics_rules.py`](../../../enterprise/analytics_rules.py)

Operational metrics and performance indicators.

## Functions

- `utilization(rented_days, available_days)`
- `average_daily_rate(revenue, rental_days)`
- `revenue_per_vehicle(revenue, vehicle_count)`
- `cancellation_rate(cancelled, total)`
- `summarize(values)`
- `percentile(values, percent)`
- `growth_rate(previous, current)`
- `moving_average(values, window)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
