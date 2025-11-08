import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI

# Alembic specific imports
from alembic.config import Config
from alembic import command
from sqlalchemy.future import select # Used in Alembic env.py for connection

####from .crud.session import async_engine, Base
from .routers import users 

# Function to run Alembic migrations asynchronously
async def run_migrations():
    print("Running Alembic migrations...")
    alembic_cfg = Config("alembic.ini") # Path to your alembic.ini file
    # Adjust script_location if alembic.ini or versions directory is not in the root
    #alembic_cfg.set_main_option("script_location", "alembic")
    
    command.upgrade(alembic_cfg, "head")
    print("Alembic migrations finished.")

@asynccontextmanager
async def walf_lifespan(app: FastAPI):
    # On Start
    print("@LIFESPAN: Starting...")
    #Base.metadata.create_all(bind=async_engine)
    
    # Run Alembic migrations
    # It's good practice to ensure the database connection is available
    # before running migrations. In most async setups, Alembic's env.py
    # will handle connecting using the configured async_engine.
    try:
        await run_migrations()
        
    except Exception as e:
        print(f"Error during Alembic migrations: {e}")
        # Depending on your deployment strategy, you might want to raise
        # the exception to prevent the app from starting with an unmigrated DB.
        raise e
    
    yield
    # On Shutdown
    print("@LIFESPAN: Shutting down...")

# Your FastAPI app instance
app = FastAPI(title="Walf", version="0.0.1", debug=True, description="Text based adventurer!", lifespan=walf_lifespan)

# Example endpoint to show the app is running
@app.get("/")
async def read_root():
    return {"message": "Welcome to Walf the 1!"}

app.include_router(users.router)
