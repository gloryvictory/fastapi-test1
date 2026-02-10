from sqlalchemy import Column, Text
from .base import BaseModel


class ROrg(BaseModel):
    __tablename__ = "r_org"
    __table_args__ = {"schema": "gsx2test"}
    
    name_ru = Column(Text, nullable=False)