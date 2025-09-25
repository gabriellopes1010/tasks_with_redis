"""
Module responsible for a task facade
"""
from datetime import datetime

from beanie import WriteRules

from src.apps.core.models.category_model import CategorySchema
from src.apps.core.models.task_model import TaskBase, TaskSchema
from src.apps.shared.response import CustomResponse
from src.log import get_logger

logger = get_logger(__name__)

class TaskFacade:
    """
    Class responsible for methods associate a task
    """

    @staticmethod
    async def create_task(task: TaskBase) -> CustomResponse:
        """
        Method responsible for a create task
        """
        try:
            logger.info("[Facade] Starting create task")
            task.created_at = datetime.now()
            find_category = await CategorySchema.get(task.category)
            logger.warning(find_category)
            if not find_category:
                logger.warning("[Facade] Category not found with id: %s", task.category_id)
                return CustomResponse.failure(message=f"Category not found with id: {task.category_id}")

            task_data = task.model_dump(exclude_unset=True, exclude={"category_id"})
            task_data["created_at"] = datetime.now()

            if find_category:
                task_data["category"] = find_category


            created_task = await TaskSchema(**task_data).insert(link_rule=WriteRules.WRITE)

            return CustomResponse.success(message="task create with success", data=created_task)

        except ValueError as err:
            logger.error("Error creating task (valueError): %s", err)
            return CustomResponse.failure(message=str(err))

    @staticmethod
    async def get_task() -> CustomResponse:
        """
        Method responsible for a get all tasks
        """
        try:
            logger.info("[Facade] Starting get all tasks")
            find_all_tasks = await TaskSchema.find().to_list()

            return CustomResponse.success(message="Get all tasks with successful", data=find_all_tasks)

        except Exception as err:
            logger.error("Error in retrived all tasks: %s", err)
            return CustomResponse.failure(message="Error in retrieve all tasks {}".format(str(err)))