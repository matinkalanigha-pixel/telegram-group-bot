import sqlite3
import tempfile
import unittest
from pathlib import Path

from tools.check_database import check_database


class DatabaseHealthTests(unittest.TestCase):
    def test_valid_sqlite_database_passes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "bot.db"
            with sqlite3.connect(db_path) as connection:
                connection.execute("CREATE TABLE sample (id INTEGER PRIMARY KEY)")
            self.assertEqual(check_database(db_path), (True, "SQLite quick_check: ok"))

    def test_missing_database_is_reported(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            ok, message = check_database(Path(temp_dir) / "missing.db")
            self.assertFalse(ok)
            self.assertIn("does not exist", message)

    def test_directory_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            ok, message = check_database(temp_dir)
            self.assertFalse(ok)
            self.assertIn("regular file", message)

    def test_non_sqlite_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            bad = Path(temp_dir) / "not-a-db.sqlite"
            bad.write_text("not a sqlite database", encoding="utf-8")
            ok, message = check_database(bad)
            self.assertFalse(ok)
            self.assertIn("not a valid SQLite database", message)


if __name__ == "__main__":
    unittest.main(verbosity=2)
