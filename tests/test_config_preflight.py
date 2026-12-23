import unittest

from tools.validate_config import validate_config


class ConfigPreflightTests(unittest.TestCase):
    def test_missing_token_is_rejected(self):
        self.assertIn("BOT_TOKEN is missing.", validate_config({}))

    def test_malformed_token_is_rejected_without_echoing_secret(self):
        secret = "not-a-real-token-value"
        errors = validate_config({"BOT_TOKEN": secret, "DB_PATH": "bot.db"})
        self.assertTrue(any("BOT_TOKEN" in item for item in errors))
        self.assertNotIn(secret, " ".join(errors))

    def test_valid_token_and_default_database_path_pass(self):
        token = "123456789:" + "A" * 32
        self.assertEqual(validate_config({"BOT_TOKEN": token}), [])

    def test_empty_database_path_is_rejected(self):
        token = "123456789:" + "A" * 32
        self.assertIn("DB_PATH must not be empty.", validate_config({"BOT_TOKEN": token, "DB_PATH": " "}))

    def test_blank_token_is_treated_as_missing(self):
        self.assertIn("BOT_TOKEN is missing.", validate_config({"BOT_TOKEN": "  "}))


if __name__ == "__main__":
    unittest.main(verbosity=2)
