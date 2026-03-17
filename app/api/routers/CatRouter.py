import logging
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.api.models.CatRequest import CatRequest
from app.application.RegisterCat import RegisterCat
from app.domain.Cat import Cat
from app.infrastructure.database import get_session

router = APIRouter(prefix="/cats")

logger = logging.getLogger(__name__)


@router.get("/", response_model=list[Cat])
def list_cats(session: Session = Depends(get_session)) -> list[Cat]:
    return session.exec(select(Cat)).all()


@router.get("/{cat_id}", response_model=Cat)
def get_cat(cat_id: UUID, session: Session = Depends(get_session)) -> Cat:
    cat = session.get(Cat, cat_id)
    if not cat:
        logger.warning(f"Cat not found: {cat_id}")
        raise HTTPException(status_code=404, detail="Cat not found")
    return cat


@router.post("/", status_code=201)
def register_cat(cat_request: CatRequest, session: Session = Depends(get_session)) -> UUID:
    logger.info(f"Incoming cat registration: {cat_request.name}")
    return RegisterCat(session).execute(
        name=cat_request.name,
        date_of_birth=cat_request.date_of_birth,
    )


@router.put("/{cat_id}", response_model=Cat)
def update_cat(cat_id: UUID, cat_request: CatRequest, session: Session = Depends(get_session)) -> Cat:
    cat = session.get(Cat, cat_id)
    if not cat:
        logger.warning(f"Cat not found for update: {cat_id}")
        raise HTTPException(status_code=404, detail="Cat not found")
    cat.name = cat_request.name
    cat.date_of_birth = cat_request.date_of_birth
    session.add(cat)
    session.commit()
    session.refresh(cat)
    logger.info(f"Updated cat: {cat_id}")
    return cat


@router.delete("/{cat_id}", status_code=204)
def delete_cat(cat_id: UUID, session: Session = Depends(get_session)) -> None:
    cat = session.get(Cat, cat_id)
    if not cat:
        logger.warning(f"Cat not found for deletion: {cat_id}")
        raise HTTPException(status_code=404, detail="Cat not found")
    session.delete(cat)
    session.commit()
    logger.info(f"Deleted cat: {cat_id}")
