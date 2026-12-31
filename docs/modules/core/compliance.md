# `core.compliance`

Source: [`core/compliance.py`](../../../core/compliance.py)

Operational compliance checklist and evidence register.

## Classes

### `CheckState(str, Enum)`

### `ComplianceCheck`

Fields:
- `code` (`str`)
- `title` (`str`)
- `due_on` (`date`)
- `owner` (`str`)
- `state` (`CheckState`)
- `evidence` (`list`)
- `notes` (`str`)

Methods:
- `complete(self, state, reviewer, notes)`
- `attach(self, reference, description)`

### `ComplianceRegister`

Fields:
- `checks` (`dict`)

Methods:
- `add(self, check)`
- `overdue(self, as_of = None)`
- `score(self)`
- `summary(self)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
