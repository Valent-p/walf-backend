import os
from dotenv import load_dotenv

# Import async specific components
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base # Assuming you're using declarative base

load_dotenv()

# Define your DATABASE_URL, ensuring it uses an async driver (e.g., sqlite+aiosqlite or postgresql+asyncpg)
# Get the URL from environment variables, ensure it's suitable for async
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is not set.")

# 1. Create an AsyncEngine
#    - create_async_engine is used for async operations.
#    - The `echo=True` will still print SQL statements.
#    - `check_same_thread` is generally not needed for async SQLite with aiosqlite,
#      as async drivers typically handle connection pooling differently.
async_engine = create_async_engine(
    DATABASE_URL,
    echo=True
)

# 2. Create an AsyncSessionLocal
#    - async_sessionmaker is used to create asynchronous session objects.
#    - bind=async_engine links it to our async engine.
#    - expire_on_commit=False is a common setting for async sessions
#      to prevent objects from being expired immediately after a commit,
#      which can lead to issues when accessing relationships later in an async context.
AsyncSessionLocal = async_sessionmaker(
    bind=async_engine,
    autoflush=False,
    expire_on_commit=False,
    class_=AsyncSession # Specify AsyncSession as the session class
)

# You'll likely have a Base for your models
# For demonstration purposes:
Base = declarative_base()

async def get_async_db():
    """FastAPI dependency that yields an asynchronous DB session."""
    
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close() # Use await for closing the async session