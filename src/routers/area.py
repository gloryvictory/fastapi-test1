from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from uuid import UUID

from ..database import get_db
from ..crud import area_crud
from ..schemas.area import AreaCreate, AreaUpdate, AreaResponse

router = APIRouter(prefix="/areas", tags=["areas"])


@router.post("/", response_model=AreaResponse, status_code=201)
def create_area(
    *, db: Session = Depends(get_db), area_in: AreaCreate
) -> AreaResponse:
    area = area_crud.get_by_name(db, name=area_in.name_ru)
    if area:
        raise HTTPException(
            status_code=400,
            detail="Area with this name already exists"
        )
    return area_crud.create(db=db, obj_in=area_in)


@router.get("/{area_id}", response_model=AreaResponse)
def read_area(
    *, db: Session = Depends(get_db), area_id: UUID
) -> AreaResponse:
    area = area_crud.get(db, id=area_id)
    if not area:
        raise HTTPException(status_code=404, detail="Area not found")
    return area


@router.get("/", response_model=List[AreaResponse])
def read_areas(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    name: Optional[str] = Query(None)
) -> List[AreaResponse]:
    if name:
        areas = area_crud.get_multi_by_name(
            db=db, name=name, skip=skip, limit=limit
        )
    else:
        areas = area_crud.get_multi(db=db, skip=skip, limit=limit)
    return areas


@router.put("/{area_id}", response_model=AreaResponse)
def update_area(
    *,
    db: Session = Depends(get_db),
    area_id: UUID,
    area_in: AreaUpdate
) -> AreaResponse:
    area = area_crud.get(db, id=area_id)
    if not area:
        raise HTTPException(status_code=404, detail="Area not found")
    
    if area_in.name_ru:
        existing_area = area_crud.get_by_name(db, name=area_in.name_ru)
        if existing_area and existing_area.guid != area_id:
            raise HTTPException(
                status_code=400,
                detail="Area with this name already exists"
            )
    
    return area_crud.update(db=db, db_obj=area, obj_in=area_in)


@router.delete("/{area_id}", response_model=AreaResponse)
def delete_area(
    *, db: Session = Depends(get_db), area_id: UUID
) -> AreaResponse:
    area = area_crud.get(db, id=area_id)
    if not area:
        raise HTTPException(status_code=404, detail="Area not found")
    return area_crud.remove(db=db, id=area_id)