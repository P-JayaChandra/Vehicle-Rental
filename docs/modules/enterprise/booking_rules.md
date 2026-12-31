# `enterprise.booking_rules`

Source: [`enterprise/booking_rules.py`](../../../enterprise/booking_rules.py)

Booking lifecycle, eligibility and cancellation calculations.

## Constants

- `_TRANSITIONS`

## Classes

### `BookingStatus(str, Enum)`

## Functions

- `transition(old, new)`
- `validate_period(start: date, end: date, today: date)`
- `cancellation_refund(total, days_before_start, policy = None)`
- `extension_total(daily_rate, extra_days, service_fee = 0)`
- `calculate_late_fee(daily_rate, late_days, rate = 1.5)`
- `eligible_driver(age, license_years, minimum_age = 21, minimum_experience = 1)`
- `booking_reference(sequence, year)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
