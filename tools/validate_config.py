#!/usr/bin/env python3
"""Preflight validation for the Telegram bot's environment configuration."""
from __future__ import annotations

import os
import re
from collections.abc import Mapping

_TOKEN_RE = re.compile(r"\A[0-9]+:[A-Za-z0-9_-]{20,}\Z")


def validate_config(env: Mapping[str, str] | None = None) -> list[str]:
    values = os.environ if env is None else env
    errors: list[str] = []
    token = str(values.get("BOT_TOKEN", "")).strip()
    if not token:
        errors.append("BOT_TOKEN is missing.")
    elif not _TOKEN_RE.fullmatch(token):
        errors.append("BOT_TOKEN does not match the expected token format.")

    db_path = str(values.get("DB_PATH", "bot_data.db")).strip()
    if not db_path:
        errors.append("DB_PATH must not be empty.")
    return errors


def main() -> int:
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass

    errors = validate_config()
    if errors:
        print("Configuration check failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Configuration looks valid. BOT_TOKEN was not displayed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
