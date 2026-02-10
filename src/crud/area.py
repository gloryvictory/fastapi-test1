from typing import List, Optional
from sqlalchemy.orm import Session

from ..models.area import RArea
from ..schemas.area import AreaCreate, AreaUpdate
from .base import CRUDBase


class CRUDArea(CRUDBase[RArea, AreaCreate, AreaUpdate]):
    def get_by_name(self, db: Session, *, name: str) -> Optional[RArea]:
        return db.query(RArea).filter(RArea.name_ru == name).first()

    def get_multi_by_name(
        self, db: Session, *, name: str, skip: int = 0, limit: int = 100
    ) -> List[RArea]:
        return (
            db.query(self.model)
            .filter(RArea.name_ru.contains(name))
            .offset(skip)
            .limit(limit)
            .all()
        )


area_crud = CRUDArea(RArea)