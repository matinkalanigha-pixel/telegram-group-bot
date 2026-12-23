# Configuration preflight check

Before starting the bot, you can validate the required environment settings:

```bash
python tools/validate_config.py
```

The check reads `BOT_TOKEN` and the optional `DB_PATH` setting. It never prints
the token value. The default database path is `bot_data.db`.

Install the project's requirements first so the optional `.env` loader is
available. Environment variables exported by the shell are also supported.
