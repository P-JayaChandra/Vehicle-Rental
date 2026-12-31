# `core.feedback`

Source: [`core/feedback.py`](../../../core/feedback.py)

Review moderation and rating aggregation.

## Classes

### `Review`

Fields:
- `customer_id` (`int`)
- `vehicle_id` (`int`)
- `rating` (`int`)
- `comment` (`str`)
- `approved` (`bool`)

Methods:
- `__post_init__(self)`

## Functions

- `average_rating(reviews, approved_only = True)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
