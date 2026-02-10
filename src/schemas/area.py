from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from uuid import UUID


class AreaBase(BaseModel):
    name_ru: str = Field(..., min_length=1, max_length=500)


class AreaCreate(AreaBase):
    pass


class AreaUpdate(BaseModel):
    name_ru: Optional[str] = Field(None, min_length=1, max_length=500)


class AreaResponse(AreaBase):
    guid: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True