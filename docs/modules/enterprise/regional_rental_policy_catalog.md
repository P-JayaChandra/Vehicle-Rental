# `enterprise.regional_rental_policy_catalog`

Source: [`enterprise/regional_rental_policy_catalog.py`](../../../enterprise/regional_rental_policy_catalog.py)

Regional vehicle-rental policy catalogue containing 120,000 deterministic policy records mapping region IDs and policy IDs to pricing, deposit, mileage, late-return and minimum-age limits.

## Constants

- `REGIONAL_POLICY_RECORDS: tuple[tuple[str, str, int, int, int, int], ...]`

## Functions

### `find_policy(policy_id: str)`
Return one policy record by its stable identifier, or `None` if not found.

### `policies_for_region(region_id: str)`
Return all policy records belonging to a region as a tuple.
