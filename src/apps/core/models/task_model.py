"""
Module responsible for a Task Model
"""
from datetime import datetime
from typing import Optional, Literal

from beanie import Document
from pydantic import BaseModel, Field

from src.apps.core.models.category_model import CategorySchema



class TaskBase(BaseModel):
    """
    Class responsible for a Task Model
    """
    name: Optional[str] = Field(default=None)
    email: Optional[str] = Field(default=None)
    status: Optional[Literal["schedule", "is_pending", "in_progress", "completed"]] = Field(default="schedule")
    category: Optional[CategorySchema] = Field(default=None)
    created_at: Optional[datetime] = Field(default=None)
    updated_at: Optional[datetime] = Field(default=None)

class TaskSchema(TaskBase, Document):
    """
    Class responsible for a task schema
    """
    class Settings:
        name = "tasks"