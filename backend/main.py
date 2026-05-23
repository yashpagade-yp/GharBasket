from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from commons.loggers import get_logger
from core.apis.api import api_router
from core.config import get_settings
from core.crud.user_crud import ensure_user_indexes
from core.database.database import close_mongo_connection, connect_to_mongo, get_db

settings = get_settings()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongo()
    db = get_db()
    if db is not None:
        await ensure_user_indexes(db)
        logger.info("Database indexes verified.")
    yield
    await close_mongo_connection()


app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version,
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.api_prefix)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Gharbasket API!",
        "docs": "/docs",
        "api_prefix": settings.api_prefix,
    }


@app.get("/health")
async def health():
    return {"status": "ok", "service": settings.app_name}
