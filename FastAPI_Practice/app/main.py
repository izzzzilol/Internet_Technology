
from fastapi import FastAPI
from sqlalchemy import text

from app.database import engine
from app.routers import projects, tasks


app = FastAPI(
    title="FastAPI Practice",
    description="Практическая работа по FastAPI",
    version="1.0.0"
)


app.include_router(
    projects.router,
    prefix="/v1"
)

app.include_router(
    tasks.router,
    prefix="/v1"
)


@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ok",
            "database": "connected"
        }

    except Exception:
        return {
            "status": "error",
            "database": "disconnected"
        }
