# SQLite database health check

The repository includes a read-only diagnostic command for checking the
configured SQLite database:

```bash
python tools/check_database.py
```

It reads `DB_PATH` (default: `bot_data.db`) and runs SQLite's `PRAGMA
quick_check` without modifying the database. It is intended for diagnostics,
not as a replacement for a backup before maintenance.
