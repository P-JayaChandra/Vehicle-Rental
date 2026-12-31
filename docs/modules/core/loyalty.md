# `core.loyalty`

Source: [`core/loyalty.py`](../../../core/loyalty.py)

Customer loyalty points, tiers, and reward redemption.

## Classes

### `Tier(IntEnum)`

### `LoyaltyAccount`

Fields:
- `customer_id` (`int`)
- `points` (`int`)
- `lifetime_points` (`int`)
- `ledger` (`list`)

Methods:
- `tier(self)`
- `earn(self, booking_amount, booking_id)`
- `redeem(self, points, reward_code)`
- `adjust(self, points, reason, operator)`
- `statement(self)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
