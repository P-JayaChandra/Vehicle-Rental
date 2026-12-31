# `enterprise.customer_rules`

Source: [`enterprise/customer_rules.py`](../../../enterprise/customer_rules.py)

Customer profile, document and account eligibility rules.

## Constants

- `EMAIL`
- `PHONE`

## Functions

- `normalize_email(value)`
- `normalize_phone(value)`
- `validate_password(value)`
- `age_on(birth_date: date, as_of: date)`
- `document_expired(expiry: date, today: date)`
- `profile_completeness(profile, required_fields)`
- `mask_identifier(value, visible = 4)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
