# `core.insurance`

Source: [`core/insurance.py`](../../../core/insurance.py)

Insurance policy lifecycle and rental coverage calculations.

## Classes

### `PolicyState(str, Enum)`

### `InsurancePolicy`

Fields:
- `policy_id` (`str`)
- `vehicle_id` (`int`)
- `provider` (`str`)
- `coverage_limit` (`Decimal`)
- `deductible` (`Decimal`)
- `starts_on` (`date`)
- `ends_on` (`date`)
- `state` (`PolicyState`)
- `claim_total` (`Decimal`)

Methods:
- `validate(self)`
- `activate(self, today = None)`
- `suspend(self)`
- `record_claim(self, amount)`
- `expire(self, today = None)`
- `to_dict(self)`

## Functions

- `coverage_for_rental(policy, pickup, dropoff)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
