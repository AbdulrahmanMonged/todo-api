from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field
from pydantic.json_schema import SkipJsonSchema


class TodoModel(BaseModel):
    id: SkipJsonSchema[str] = Field(default=None, max_length=6, min_length=6)
    title: str = Field(min_length=3)
    description: str = Field(min_length=3)
    tags: list[str] = Field(default=[])
    createdAt: SkipJsonSchema[datetime] = Field(default=None)
    updatedAt: SkipJsonSchema[datetime] = Field(default=None)
    
    model_config = ConfigDict(from_attributes=True)


class HealthModel(BaseModel):
    status: str
    health: str
    version: str
