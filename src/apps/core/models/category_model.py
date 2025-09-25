"""
Module responsible for a category model
"""
from datetime import datetime
from typing import Optional, Annotated

from beanie import Document, Indexed
from pydantic import BaseModel, Field


class CategoryBase(BaseModel):
    """
    Class responsible for a category base
    """
    name: Optional[str] = Field(default=None)
    is_enabled: Optional[bool] = Field(default=False)
    created_at: Optional[datetime] = Field(default=None)
    updated_at: Optional[datetime] = Field(default=None)

class CategorySchema(CategoryBase, Document):
    """
    Class responsible for a category schema
    """
    name: Annotated[str, Indexed(unique=True)]

    class Settings:
        name = "category"