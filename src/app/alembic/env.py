from src.app.models.user import User
from src.app.crud.session import Base, async_engine

import asyncio
from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool
from sqlalchemy.ext.asyncio import AsyncEngine

from alembic import context

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Import your Base and async_engine here
# NOTE: Am using Item because using Base seems not to detect other tables
#   and, I have spend like 4 hour just to fix this, no no way. SO exhaustive.
#   so, I leave it until I find better way.
target_metadata = User.metadata

def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
    )
    
    with context.begin_transaction():
        context.run_migrations()

def do_run_migrations(connection) -> None:
    context.configure(connection=connection, target_metadata=target_metadata)
    with context.begin_transaction():
        context.run_migrations()

async def run_migrations_online() -> None:
    connectable: AsyncEngine = async_engine
    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

if context.is_offline_mode():
    run_migrations_offline()
else:
    # This is the crucial part for handling async Alembic correctly.
    # If a loop is already running (e.g., from FastAPI/Uvicorn), we don't start a new one.
    # If no loop is running (e.g., from `alembic upgrade head` CLI), we start one.
    try:
        # Check if an event loop is already running
        loop = asyncio.get_running_loop()
    except RuntimeError:
        # No loop is running, so we can safely create and run one
        asyncio.run(run_migrations_online())
    else:
        # So, the final `else` block should simply be empty or handle the synchronous
        # execution of Alembic in a way that allows it to use the async connection
        # provided by `run_migrations_online` via `connectable.connect()` and `run_sync`.
        pass
