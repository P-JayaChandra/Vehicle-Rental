# `core.driver`

Source: [`core/driver.py`](../../../core/driver.py)

Driver eligibility and licence verification rules.

## Classes

### `Verification(str, Enum)`

### `DriverProfile`

Fields:
- `customer_id` (`int`)
- `full_name` (`str`)
- `date_of_birth` (`date`)
- `licence_number` (`str`)
- `licence_expiry` (`date`)
- `categories` (`set`)
- `verification` (`Verification`)
- `violations` (`int`)

Methods:
- `age_on(self, day = None)`
- `verify(self, reviewer, approved, notes = '')`
- `eligible(self, vehicle_category, day = None, minimum_age = 21)`
- `add_violation(self, points, reason)`
- `renew_licence(self, new_number, new_expiry)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
