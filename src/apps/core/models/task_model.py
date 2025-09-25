"""
Module responsible for a Task Model
"""
from datetime import datetime
from typing import Optional, Literal, Union

from beanie import Document, Link
from pydantic import BaseModel, Field

from src.apps.core.models.category_model import CategorySchema, CategoryBase



class TaskBase(BaseModel):
    """
    Class responsible for a Task Model
    """
    name: Optional[str] = Field(default=None)
    email: Optional[str] = Field(default=None)
    status: Optional[Literal["schedule", "is_pending", "in_progress", "completed"]] = Field(default="schedule")
    category: Optional[Union[str, CategoryBase ,CategorySchema]]
    created_at: Optional[datetime] = Field(default=None)
    updated_at: Optional[datetime] = Field(default=None)

class TaskSchema(TaskBase, Document):
    """
    Class responsible for a task schema
    """
    category: Optional[Link[CategorySchema]] = Field(default=None)  # Link permanece no schema do banco


    class Settings:
        name = "tasks"