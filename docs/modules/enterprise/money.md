# `enterprise.money`

Source: [`enterprise/money.py`](../../../enterprise/money.py)

Money parsing, rounding and allocation helpers.

## Constants

- `CENT`

## Classes

### `Money`

Fields:
- `value` (`Decimal`)
- `currency` (`str`)

Methods:
- `__post_init__(self)`
- `format(self)`

## Functions

- `amount(value)`
- `non_negative(value)`
- `percentage(base, rate)`
- `add_tax(base, rate)`
- `allocate(total, weights)`
- `apply_discount(price, rate)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
