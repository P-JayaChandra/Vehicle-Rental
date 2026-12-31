# `core.invoices`

Source: [`core/invoices.py`](../../../core/invoices.py)

Invoice creation, tax breakdown, and payment reconciliation.

## Classes

### `InvoiceStatus(str, Enum)`

### `InvoiceLine`

Fields:
- `description` (`str`)
- `quantity` (`Decimal`)
- `unit_price` (`Decimal`)
- `taxable` (`bool`)

Methods:
- `total(self)`

### `Invoice`

Fields:
- `invoice_number` (`str`)
- `customer_id` (`int`)
- `booking_id` (`int`)
- `issued_on` (`date`)
- `tax_rate` (`Decimal`)
- `lines` (`list`)
- `payments` (`list`)
- `status` (`InvoiceStatus`)

Methods:
- `subtotal(self)`
- `taxable_total(self)`
- `tax(self)`
- `total(self)`
- `paid(self)`
- `balance(self)`
- `add_line(self, description, quantity, unit_price, taxable = True)`
- `issue(self)`
- `record_payment(self, amount, reference, paid_on = None)`
- `void(self, reason)`

## Functions

- `money(value)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
