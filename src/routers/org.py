from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from uuid import UUID

from ..database import get_db
from ..crud import org_crud
from ..schemas.org import OrgCreate, OrgUpdate, OrgResponse

router = APIRouter(prefix="/orgs", tags=["organizations"])


@router.post("/", response_model=OrgResponse, status_code=201)
def create_org(
    *, db: Session = Depends(get_db), org_in: OrgCreate
) -> OrgResponse:
    org = org_crud.get_by_name(db, name=org_in.name_ru)
    if org:
        raise HTTPException(
            status_code=400,
            detail="Organization with this name already exists"
        )
    return org_crud.create(db=db, obj_in=org_in)


@router.get("/{org_id}", response_model=OrgResponse)
def read_org(
    *, db: Session = Depends(get_db), org_id: UUID
) -> OrgResponse:
    org = org_crud.get(db, id=org_id)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    return org


@router.get("/", response_model=List[OrgResponse])
def read_orgs(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    name: Optional[str] = Query(None)
) -> List[OrgResponse]:
    if name:
        orgs = org_crud.get_multi_by_name(
            db=db, name=name, skip=skip, limit=limit
        )
    else:
        orgs = org_crud.get_multi(db=db, skip=skip, limit=limit)
    return orgs


@router.put("/{org_id}", response_model=OrgResponse)
def update_org(
    *,
    db: Session = Depends(get_db),
    org_id: UUID,
    org_in: OrgUpdate
) -> OrgResponse:
    org = org_crud.get(db, id=org_id)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    
    if org_in.name_ru:
        existing_org = org_crud.get_by_name(db, name=org_in.name_ru)
        if existing_org and existing_org.guid != org_id:
            raise HTTPException(
                status_code=400,
                detail="Organization with this name already exists"
            )
    
    return org_crud.update(db=db, db_obj=org, obj_in=org_in)


@router.delete("/{org_id}", response_model=OrgResponse)
def delete_org(
    *, db: Session = Depends(get_db), org_id: UUID
) -> OrgResponse:
    org = org_crud.get(db, id=org_id)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    return org_crud.remove(db=db, id=org_id)