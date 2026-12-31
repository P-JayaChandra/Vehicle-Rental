# `enterprise.document_rules`

Source: [`enterprise/document_rules.py`](../../../enterprise/document_rules.py)

Document numbering and retention policies.

## Functions

- `document_number(prefix, year, sequence, width = 6)`
- `retention_expiry(created: date, years: int)`
- `should_archive(created: date, today: date, retention_days: int)`
- `validate_file_name(name)`
- `safe_extension(name, allowed)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
