from sqlalchemy import Column, Text
from .base import BaseModel


class RArea(BaseModel):
    __tablename__ = "r_area"
    __table_args__ = {"schema": "gsx2test"}
    
    name_ru = Column(Text, nullable=False)