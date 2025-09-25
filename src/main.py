"""
Module main
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.apps.category import resource as category
from src.apps.tasks import resource as task
from src.infrastructure.database.database_odm import init_db
from src.log import get_logger

logger = get_logger(__name__)

app = FastAPI(
    title="Gestão de tasks",
    description="gerenciamento de tasks diárias",
    version="1.0.0",
    docs_url="/documentation",
    redoc_url=None
)

origins = [
    "http://0.0.0:8000",
    "http://localhost:8000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    """
    Events that will be executed when the application starts
    """
    logger.info("Starting app and database.... %s")
    await init_db()

    # app.include_router(task.router)

    app.include_router(category.router)
    app.include_router(task.router)

