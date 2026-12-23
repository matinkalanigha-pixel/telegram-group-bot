#!/usr/bin/env python3
"""Run a read-only SQLite quick_check against the bot database."""
from __future__ import annotations

import os
import sqlite3
from pathlib import Path
from urllib.parse import quote


def check_database(database_path: str | Path) -> tuple[bool, str]:
    path = Path(database_path).expanduser()
    if not path.exists():
        return False, "Database file does not exist."
    if not path.is_file():
        return False, "Database path is not a regular file."

    uri = "file:" + quote(str(path.resolve()), safe="/") + "?mode=ro"
    try:
        connection = sqlite3.connect(uri, uri=True, timeout=2.0)
        try:
            rows = connection.execute("PRAGMA quick_check").fetchall()
        finally:
            connection.close()
    except sqlite3.Error:
        return False, "Database is not a valid SQLite database or could not be read."

    if rows == [("ok",)]:
        return True, "SQLite quick_check: ok"
    return False, "SQLite quick_check reported an integrity problem."


def main() -> int:
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass

    db_path = os.environ.get("DB_PATH", "bot_data.db")
    ok, message = check_database(db_path)
    print(message)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
