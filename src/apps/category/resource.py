"""
Module responsible for a category resource
"""
from typing import Dict

from fastapi import APIRouter, status
from starlette.responses import JSONResponse

from src.apps.category.facade import CategoryFacade
from src.apps.core.models.category_model import CategoryBase
from src.apps.shared.serialize import SerializationFilter
from src.log import get_logger

logger = get_logger(__name__)
router = APIRouter(
    prefix="/v1",
    tags=["category"]
)

@router.post("/category", response_model=Dict[str, CategoryBase])
async def create_category(category: CategoryBase) -> JSONResponse:
    """
    Function responsible for a create category
    """
    logger.info("[Resource] Starting create category...")
    created_category = await CategoryFacade.create_category(category=category)
    if created_category["status"] == "success":
        logger.info("[Resource] Category created with success")
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "status": "success",
                "message": created_category["message"],
                "data": SerializationFilter.response(created_category["data"])
            }
        )

    logger.warning("[Resource] Task create failure")
    return JSONResponse(
        status_code=status.HTTP_302_FOUND,
        content={
            "status": "failure",
            "message": created_category["message"]
        }
    )

@router.get("/category", response_model=Dict[str, CategoryBase])
async def get_category() -> JSONResponse:
    """
    Function responsible for a get all category's
    """
    logger.info("[Resource] Starting all get category's")
    get_categories = await CategoryFacade.get_categories()
    if get_categories["status"] == "success":
        logger.info("[Resource] all categories retrieved successful")
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "status": "success",
                "message": get_categories["message"],
                "data": SerializationFilter.response(get_categories["data"])
            }
        )

    logger.warning("[Resource] Error in retrieved categories")
    return JSONResponse(
        status_code=status.HTTP_302_FOUND,
        content={
            "status": "failure",
            "message": get_categories["message"]
        }
    )

@router.put("/category/{category_id}", response_model=Dict[str, CategoryBase])
async def put_category(category_id: str, category: CategoryBase) -> JSONResponse:
    """
    Function responsible for a put category
    """
    logger.info("[Resource] Starting put category")

    updated_category = await CategoryFacade.update_category(category_id=category_id, category=category)
    if updated_category["status"] == "success":
        logger.info("Category updated with success")
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "status": "success",
                "message": updated_category["message"],
                "data": SerializationFilter.response(updated_category["data"])
            }
        )

    logger.warning("[Resource] category not found: %s", category_id)
    return JSONResponse(
        status_code=status.HTTP_302_FOUND,
        content={
            "status": "success",
            "message": updated_category["message"]
        }
    )

@router.delete("/category/{category_id}", response_model=Dict[str, str])
async def delete_category(category_id: str) -> JSONResponse:
    """
    Function responsible for a delete category
    """
    logger.info("[Resource] Starting delete category")

    deleted_category = await CategoryFacade.delete_category(category_id=category_id)
    if deleted_category["status"] == "success":
        logger.info("[Resource] Delete category with successful")
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "status": "success",
                "message": deleted_category["message"]
            }
        )

    logger.warning("[Resource] Error in delete category")
    return JSONResponse(
        status_code=status.HTTP_302_FOUND,
        content={
            "status": "failure",
            "message": deleted_category["message"]
        }
    )

