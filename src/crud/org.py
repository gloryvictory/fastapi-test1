from typing import List, Optional
from sqlalchemy.orm import Session

from ..models.org import ROrg
from ..schemas.org import OrgCreate, OrgUpdate
from .base import CRUDBase


class CRUDOrg(CRUDBase[ROrg, OrgCreate, OrgUpdate]):
    def get_by_name(self, db: Session, *, name: str) -> Optional[ROrg]:
        return db.query(ROrg).filter(ROrg.name_ru == name).first()

    def get_multi_by_name(
        self, db: Session, *, name: str, skip: int = 0, limit: int = 100
    ) -> List[ROrg]:
        return (
            db.query(self.model)
            .filter(ROrg.name_ru.contains(name))
            .offset(skip)
            .limit(limit)
            .all()
        )


org_crud = CRUDOrg(ROrg)