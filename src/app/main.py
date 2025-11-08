from .crud.session import engine
from .models.base import Base
from .routers import users

from fastapi import FastAPI
from contextlib import asynccontextmanager

@asynccontextmanager
async def walf_lifespan(app: FastAPI):
    # On Start
    print("@LIFESPAN: Starting...")
    # TODO: Implement Alembic migration
    
    Base.metadata.create_all(bind=engine)
    
    yield
    # On Shutdown
    print("@LIFESPAN: Shutting down...")

app = FastAPI(title="Walf", version="0.0.1", debug=True, description="Text based adventurer!", lifespan=walf_lifespan)

# All routers
app.include_router(users.router)

@app.get("/")
def test():
    return {"status": "OK"}
