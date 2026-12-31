# `enterprise.calendar_rules`

Source: [`enterprise/calendar_rules.py`](../../../enterprise/calendar_rules.py)

Calendar and rental-period rules.

## Classes

### `RentalPeriod`

Fields:
- `start` (`date`)
- `end` (`date`)

Methods:
- `__post_init__(self)`
- `days(self)`
- `overlaps(self, other)`
- `contains(self, day)`
- `weekdays(self)`
- `weekends(self)`

## Functions

- `parse_date(value: str) -> date`
- `business_days(start: date, end: date, holidays: Iterable[date] = ()) -> int`
- `month_bounds(year: int, month: int)`
- `due_date(start: date, duration_days: int) -> date`
- `late_days(due: date, returned: date) -> int`
- `split_period(period: RentalPeriod, chunk_days: int)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
