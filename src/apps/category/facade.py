"""
Module responsible for a category facade
"""
from datetime import datetime

from pymongo.errors import DuplicateKeyError

from src.apps.core.models.category_model import CategoryBase, CategorySchema
from src.apps.shared.response import CustomResponse
from src.log import get_logger

logger = get_logger(__name__)


class CategoryFacade:
    """
    Class responsible for a method associated with a category
    """

    @staticmethod
    async def create_category(category: CategoryBase) -> CustomResponse:
        """
        Method responsible for a creation category
        """
        try:
            logger.info("[Facade] starting creation category")

            category.created_at = datetime.now()
            created_category = await CategorySchema(**category.model_dump(exclude_unset=True)).insert()

            return CustomResponse.success(message="Category creation with success", data=created_category)

        except DuplicateKeyError as err:
            logger.error("Error creating crm (DuplicateKeyError): %s", err)
            return CustomResponse.failure(message="Category with already exists: {}".format(category.name))

        except ValueError as err:
            logger.error("Error creating crm (ValueError): %s", err)
            return CustomResponse.failure(message=str(err))

        except Exception as err:
            logger.error("Error creating crm (Exception): %s", err)
            return CustomResponse.failure(message="Error creating category: {}".format("category"))

    @staticmethod
    async def get_categories() -> CustomResponse:
        """
        method responsible for a get all categories
        """
        try:
            logger.info("[Facade] starting get all categories")

            all_categories = await CategorySchema.find().to_list()
            return CustomResponse.success(message="All categories retrived ith successful", data=all_categories)
        except Exception as err:
            logger.error("error in retrieved all categories: %s", err)
            return CustomResponse.failure(message="error in retrived all categories")

    @staticmethod
    async def update_category(category_id: str, category: CategoryBase) -> CustomResponse:
        """
        method responsible for a put category
        """
        logger.info("[Facade] Starting update category...")
        try:
            find_category = await CategorySchema.get(category_id)
            if find_category is None:
                logger.error("[Facade] Update category %s not found", category_id)
                return CustomResponse.failure(message="Category not found: {}".format(category_id))

            for field, value in category.model_dump(exclude_unset=True).items():
                setattr(find_category, field, value)

            find_category.updated_at = datetime.now()
            await find_category.save()
            return CustomResponse.success(message="Category updated with success: {}".format(find_category.name), data=find_category)

        except Exception as err:
            logger.error("Error updating crm (Exception): %s", err)
            return CustomResponse.failure(message="error in update category")

    @staticmethod
    async def delete_category(category_id: str) -> CustomResponse:
        """
        Method responsible for a delete category by id
        """
        try:
            logger.info("[Facade] starting delete category")
            category = await CategorySchema.get(category_id)
            if category is None:
                logger.error("[Facade] category %s not found! (delete category)", category_id)
                return CustomResponse.failure(message="Category not found with id: {}".format(category_id))

            await category.delete()
            return CustomResponse.success(message="category deleted with success: {}".format(category.name))

        except Exception as err:
            logger.error("[Facade] Error in delete caegory: %s", err)
            return CustomResponse.failure(message="Error internal")