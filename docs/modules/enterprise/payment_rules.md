# `enterprise.payment_rules`

Source: [`enterprise/payment_rules.py`](../../../enterprise/payment_rules.py)

Payment reconciliation and ledger utilities.

## Constants

- `_ALLOWED`

## Classes

### `PaymentState(str, Enum)`

## Functions

- `payment_transition(old, new)`
- `reconcile(expected, received, tolerance = Decimal('0.01'))`
- `refund_amount(captured, requested, already_refunded = 0)`
- `ledger_balance(entries)`
- `split_payment(total, parts)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
