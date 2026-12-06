import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from app.database import engine
from app.logging_config import setup_logging
from app.routers import projects, tasks

setup_logging()

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("FastAPI application started")
    yield
    logger.info("FastAPI application stopped")


app = FastAPI(
    title="FastAPI Practice",
    description="Практическая работа по FastAPI",
    version="1.0.0",
    lifespan=lifespan,
)


app.include_router(
    projects.router,
    prefix="/v1",
)

app.include_router(
    tasks.router,
    prefix="/v1",
)


@app.get("/health")
def health_check():
    logger.debug("Health check requested")

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        logger.info("Database connection is healthy")

        return {
            "status": "ok",
            "database": "connected",
        }

    except Exception:

        logger.warning("Database connection is unavailable")

        logger.exception("Database connection check failed")

        return {
            "status": "error",
            "database": "disconnected",
        }
