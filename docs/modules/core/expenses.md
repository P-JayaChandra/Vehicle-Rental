# `core.expenses`

Source: [`core/expenses.py`](../../../core/expenses.py)

Operating expense capture, categorisation, and cost reporting.

## Classes

### `ExpenseCategory(str, Enum)`

### `Expense`

Fields:
- `expense_id` (`str`)
- `vehicle_id` (`int | None`)
- `category` (`ExpenseCategory`)
- `amount` (`Decimal`)
- `incurred_on` (`date`)
- `vendor` (`str`)
- `reference` (`str`)

Methods:
- `__post_init__(self)`

### `ExpenseBook`

Fields:
- `entries` (`list`)

Methods:
- `add(self, expense)`
- `total(self, start = None, end = None, category = None)`
- `by_category(self, start = None, end = None)`
- `vehicle_cost(self, vehicle_id)`
- `remove(self, expense_id, reason)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
