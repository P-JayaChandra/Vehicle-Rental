# `core.audit`

Source: [`core/audit.py`](../../../core/audit.py)

Small audit-event abstraction; stores structured events in append-only JSONL.

## Functions

- `write_event(event, actor_id = None, entity_type = None, entity_id = None, details = None, path = 'instance/audit.jsonl')`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
