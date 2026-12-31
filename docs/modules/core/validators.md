# `core.validators`

Source: [`core/validators.py`](../../../core/validators.py)

Input validation shared by web forms and import tools.

## Functions

- `normalize_email(value)`
- `validate_phone(value)`
- `positive_decimal(value)`
- `rental_dates(start_text, end_text, today = None)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
