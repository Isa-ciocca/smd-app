"""Settings read from environment variables, with defaults for development."""

import os

DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///ledger.db")

CORS_ORIGINS = [
    origin.strip()
    for origin in os.environ.get(
        "CORS_ORIGINS", "http://localhost:5500,http://127.0.0.1:5500"
    ).split(",")
]
