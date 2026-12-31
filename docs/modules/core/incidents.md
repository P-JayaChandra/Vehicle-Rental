# `core.incidents`

Source: [`core/incidents.py`](../../../core/incidents.py)

Rental incident intake, severity triage, and resolution workflow.

## Classes

### `Severity(IntEnum)`

### `IncidentStatus(str, Enum)`

### `Incident`

Fields:
- `incident_id` (`str`)
- `booking_id` (`int`)
- `reporter_id` (`int`)
- `category` (`str`)
- `description` (`str`)
- `severity` (`Severity`)
- `status` (`IncidentStatus`)
- `evidence` (`list`)
- `timeline` (`list`)

Methods:
- `__post_init__(self)`
- `attach_evidence(self, uri, kind)`
- `assign_severity(self, severity, assessor)`
- `transition(self, status, actor, note)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
