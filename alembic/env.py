from __future__ import with_statement

import sys
from pathlib import Path
from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context


# ------------------------------------------------------------------
# PYTHONPATH — КРИТИЧЕСКИ ВАЖНО
# ------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))


# ------------------------------------------------------------------
# ALEMBIC CONFIG
# ------------------------------------------------------------------

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# ------------------------------------------------------------------
# IMPORT MODELS *ПОСЛЕ* sys.path
# ------------------------------------------------------------------

from app.infrastructure.db.base import Base
import app.infrastructure.db.models  # ОБЯЗАТЕЛЬНО


target_metadata = Base.metadata


# ------------------------------------------------------------------
# MIGRATIONS
# ------------------------------------------------------------------

def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
