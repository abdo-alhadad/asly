"""PostgreSQL, and nothing else.

Either one `DATABASE_URL` (what Neon and Supabase give you) or the separate
`POSTGRES_*` values. There is no SQLite fallback in this project.
"""

from urllib.parse import unquote, urlparse

from .env import env

DATABASE_ENGINE = "django.db.backends.postgresql"


def database_from_url(url: str) -> dict:
    """Turn `postgresql://user:pass@host:port/name?sslmode=require` into a Django config."""
    parsed = urlparse(url)
    options = {}
    if parsed.query:
        for part in parsed.query.split("&"):
            if not part:
                continue
            key, _, value = part.partition("=")
            options[key] = unquote(value)
    return {
        "ENGINE": DATABASE_ENGINE,
        "NAME": unquote(parsed.path.lstrip("/")),
        "USER": unquote(parsed.username or ""),
        "PASSWORD": unquote(parsed.password or ""),
        "HOST": parsed.hostname or "",
        "PORT": str(parsed.port or ""),
        "OPTIONS": options,
        "CONN_MAX_AGE": int(env("POSTGRES_CONN_MAX_AGE", "600")),
    }


DATABASE_URL = env("DATABASE_URL")

if DATABASE_URL:
    DATABASES = {"default": database_from_url(DATABASE_URL)}
else:
    DATABASES = {
        "default": {
            "ENGINE": DATABASE_ENGINE,
            "NAME": env("POSTGRES_DB", "asly"),
            "USER": env("POSTGRES_USER", "postgres"),
            "PASSWORD": env("POSTGRES_PASSWORD", ""),
            "HOST": env("POSTGRES_HOST", "127.0.0.1"),
            "PORT": env("POSTGRES_PORT", "5432"),
            "OPTIONS": {"sslmode": env("POSTGRES_SSLMODE", "prefer")},
            "CONN_MAX_AGE": int(env("POSTGRES_CONN_MAX_AGE", "600")),
        }
    }
