# `core.discounts`

Source: [`core/discounts.py`](../../../core/discounts.py)

Coupon validation and discount application.

## Classes

### `Coupon`

Fields:
- `code` (`str`)
- `percent` (`Decimal`)
- `expires_on` (`date`)
- `minimum_spend` (`Decimal`)
- `active` (`bool`)

## Functions

- `apply_coupon(coupon, subtotal, today = None)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
