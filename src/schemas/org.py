from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from uuid import UUID


class OrgBase(BaseModel):
    name_ru: str = Field(..., min_length=1, max_length=500)


class OrgCreate(OrgBase):
    pass


class OrgUpdate(BaseModel):
    name_ru: Optional[str] = Field(None, min_length=1, max_length=500)


class OrgResponse(OrgBase):
    guid: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True