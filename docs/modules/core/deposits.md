# `core.deposits`

Source: [`core/deposits.py`](../../../core/deposits.py)

Security deposit holds, deductions, and refunds.

## Classes

### `DepositState(str, Enum)`

### `Deposit`

Fields:
- `booking_id` (`int`)
- `held_amount` (`Decimal`)
- `state` (`DepositState`)
- `deductions` (`list`)
- `refunded` (`Decimal`)

Methods:
- `__post_init__(self)`
- `deducted(self)`
- `available(self)`
- `deduct(self, amount, category, evidence = None)`
- `refund(self, amount = None)`
- `forfeit(self, reason)`

## Functions

- `cash(v)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
