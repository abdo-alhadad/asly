"""Settings for ASLY.

Django loads this package because DJANGO_SETTINGS_MODULE is ``config.settings``.
The settings are split by topic so that each file stays short:

    env.py         reading values out of the environment and out of .env
    base.py        Django itself: apps, middleware, templates, static files, logging
    database.py    PostgreSQL (the only database this project uses)
    storefront.py  the shop's own numbers: name, phone, delivery, order numbers

Read them in that order.
"""

from .base import *  # noqa: F401,F403  (re-exported so Django sees one settings module)
from .database import *  # noqa: F401,F403
from .storefront import *  # noqa: F401,F403
