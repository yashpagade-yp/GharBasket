from motor.motor_asyncio import AsyncIOMotorClient

from commons.loggers import get_logger
from core.config import get_settings

client = None
db = None
logger = get_logger(__name__)
settings = get_settings()


async def connect_to_mongo():
    global client, db
    if not settings.mongodb_url:
        logger.warning("MONGODB_URL not found in environment variables.")
        return

    client = AsyncIOMotorClient(settings.mongodb_url)
    db = client.get_database(settings.mongodb_database)
    await db.command("ping")
    logger.info("Connected to MongoDB database '%s'.", settings.mongodb_database)


async def close_mongo_connection():
    global client
    if client:
        client.close()
        logger.info("Closed MongoDB connection.")


def get_db():
    return db
