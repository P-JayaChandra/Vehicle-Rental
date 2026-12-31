# `core.backup`

Source: [`core/backup.py`](../../../core/backup.py)

Portable SQLite/MySQL backup command helpers.

## Functions

- `backup_sqlite(database_path, destination)`
- `mysql_dump_command(host, user, database, destination)`

## Testing

Run the unit test suite with:

```bash
python -m unittest discover -s tests -v
```
