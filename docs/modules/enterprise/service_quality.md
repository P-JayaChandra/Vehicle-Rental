# `enterprise.service_quality`

Source: [`enterprise/service_quality.py`](../../../enterprise/service_quality.py)

Customer service quality and SLA measurement.

## Functions

- `response_minutes(opened: datetime, responded: datetime)`
- `resolution_hours(opened: datetime, resolved: datetime)`
- `sla_met(opened: datetime, closed: datetime, limit_hours: int, paused_hours = 0)`
- `satisfaction_score(ratings)`
- `nps_score(promoters, detractors, total)`
- `escalation_level(age_hours, priority)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
