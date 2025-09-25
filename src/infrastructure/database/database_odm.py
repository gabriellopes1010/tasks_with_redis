"""
Module for the database ODM (object Document Mapper) connection
"""
from beanie import init_beanie
import motor.motor_asyncio
from dynaconf import settings


async def init_db():
    """
    Method responsible for initializing the database mongo
    """
    client = motor.motor_asyncio.AsyncIOMotorClient(
        f"mongodb://{settings.MONGO_HOST}/{settings.MONGO_DB}"
    )

    await init_beanie(
        database=client[settings.MONGO_DB],
        document_models=[
            "src.apps.core.models.category_model.CategorySchema",
            "src.apps.core.models.task_model.TaskSchema"
        ]
    )