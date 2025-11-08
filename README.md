# walf-backend

FastAPI implementation of the text based game Walf.

## Alembic migration script

Migrate
```bash
alembic revision --autogenerate -m "Test Alembic"
alembic upgrade head
```

Init
```bash
alembic init -t async src/app/alembic
```