"""
Module responsible a task category
"""
from typing import Dict

from fastapi import APIRouter, status
from starlette.responses import JSONResponse

from src.apps.core.models.task_model import TaskBase
from src.apps.shared.serialize import SerializationFilter
from src.apps.tasks.facade import TaskFacade
from src.log import get_logger

logger = get_logger(__name__)

router = APIRouter(
    prefix="/v1",
    tags=["task"]
)

@router.post("/task", response_model=Dict[str, TaskBase])
async def create_task(task: TaskBase) -> JSONResponse:
    """
    Function responsible for a create task
    """
    logger.info("[Resource] Starting create task")

    created_task = await TaskFacade.create_task(task=task)
    if created_task["status"] == "success":
        logger.info("[Resource] Created task with success")
        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={
                "status": "success",
                "message": created_task["message"],
                "data": SerializationFilter.response(created_task["data"])
            }
        )

    logger.warning("[Resource] Task create failure")
    return JSONResponse(
        status_code=status.HTTP_302_FOUND,
        content={
            "status": "failure",
            "message": created_task["message"]
        }
    )

@router.get("/task", response_model=Dict[str, TaskBase])
async def get_task() -> JSONResponse:
    """
    Function responsible for a get task
    """
    logger.info("[Resource] Starting get all tasks")

    find_tasks = await TaskFacade.get_task()
    if find_tasks["status"] == "success":
        logger.info("[Resource] Get all tasks successful")
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "status": "successful",
                "message": find_tasks["message"],
                "data": SerializationFilter.response(find_tasks["data"])
            }
        )

    logger.warning("[Resource] Error in get all task")
    return JSONResponse(
        status_code=status.HTTP_302_FOUND,
        content={
            "status": "failure",
            "message": find_tasks["message"]
        }
    )