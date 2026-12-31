# `core.pricing`

Source: [`core/pricing.py`](../../../core/pricing.py)

Deterministic rental pricing and invoice calculations.

## Classes

### `PriceBreakdown`

Fields:
- `days` (`int`)
- `daily_rate` (`Decimal`)
- `base_amount` (`Decimal`)
- `discount` (`Decimal`)
- `tax` (`Decimal`)
- `deposit` (`Decimal`)
- `total` (`Decimal`)

## Functions

- `money(value)`
- `calculate_price(daily_rate, start: date, end: date, category = 'Car', discount_percent = 0, tax_percent = 0)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
