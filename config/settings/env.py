"""Reading settings from the environment.

A real environment variable wins. When there is none, a `.env` file at the root
of the project is read instead, which is how the shop runs on a laptop. `.env`
is git-ignored; `.env.example` is the template and holds no real secrets.
"""

import os
from pathlib import Path

# The folder that holds manage.py: the root of the project.
BASE_DIR = Path(__file__).resolve().parents[2]


def load_env_file(path: Path) -> None:
    """Read `KEY=value` lines from `path` into the environment, if the file exists."""
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env_file(BASE_DIR / ".env")


def env(name: str, default: str = "") -> str:
    """A text setting, or `default` when it is not set."""
    return os.environ.get(name, default)


def env_bool(name: str, default: bool = False) -> bool:
    """A yes/no setting: 1, true, yes or on."""
    raw_value = os.environ.get(name)
    if raw_value is None:
        return default
    return raw_value.strip().lower() in {"1", "true", "yes", "on"}


def env_list(name: str, default: str = "") -> list[str]:
    """A comma separated setting, as a list."""
    raw_value = os.environ.get(name, default)
    return [item.strip() for item in raw_value.split(",") if item.strip()]
