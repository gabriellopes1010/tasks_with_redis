"""
Module responsible for a category resource
"""
from fastapi import APIRouter, status
from starlette.responses import JSONResponse

from src.apps.core.models.category_model import CategoryBase
from src.log import get_logger

logger = get_logger(__name__)
router = APIRouter(
    prefix="/v1",
    tags=["category"]
)

@router.post("/category", response_model=[str, CategoryBase])
async def create_category(category: CategoryBase) -> JSONResponse:
    """
    Function responsible for a create category
    :param category:
    :return:
    """
    logger.info("[Resource] Starting create category...")
    create_category = await CategoryFacade.create_category(category=category)
    if create_category["status"] == "success":
        logger.info("[Resource] Category created with success")
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "status": "success",
                "message": create_category["message"],
                "data":
            }
        )