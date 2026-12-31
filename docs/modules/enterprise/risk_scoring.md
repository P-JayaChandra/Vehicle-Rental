# `enterprise.risk_scoring`

Source: [`enterprise/risk_scoring.py`](../../../enterprise/risk_scoring.py)

Transparent operational risk scoring.

## Constants

- `WEIGHTS`

## Functions

- `score_customer(metrics)`
- `score_vehicle(age, accident_count, maintenance_overdue_days, odometer)`
- `review_required(score, threshold = 60)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
