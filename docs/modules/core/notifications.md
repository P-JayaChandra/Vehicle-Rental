# `core.notifications`

Source: [`core/notifications.py`](../../../core/notifications.py)

Local notification queue adapter. No email/SMS API is required.

## Classes

### `Notification`

Fields:
- `recipient` (`str`)
- `subject` (`str`)
- `message` (`str`)
- `created_at` (`str`)
- `channel` (`str`)
- `read` (`bool`)

### `NotificationQueue`

Methods:
- `enqueue(self, recipient, subject, message)`
- `unread(self, recipient)`
- `mark_read(self, notification)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
