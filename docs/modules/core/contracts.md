# `core.contracts`

Source: [`core/contracts.py`](../../../core/contracts.py)

Rental agreement terms, signatures, and amendment tracking.

## Classes

### `ContractStatus(str, Enum)`

### `Contract`

Fields:
- `contract_id` (`str`)
- `booking_id` (`int`)
- `customer_id` (`int`)
- `terms_version` (`str`)
- `terms_text` (`str`)
- `status` (`ContractStatus`)
- `signatures` (`dict`)
- `amendments` (`list`)

Methods:
- `sign(self, party, signer, accepted, signature_hash)`
- `amend(self, version, text, approved_by)`
- `close(self, closed_by, condition_report)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
