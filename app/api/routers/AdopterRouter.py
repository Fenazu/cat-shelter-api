import logging
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.api.models.AdopterRequest import AdopterRequest
from app.application.RegisterAdopter import RegisterAdopter
from app.domain.Adopter import Adopter
from app.infrastructure.database import get_session

router = APIRouter(prefix="/adopters")

logger = logging.getLogger(__name__)


@router.get("/", response_model=list[Adopter])
def list_adopters(session: Session = Depends(get_session)) -> list[Adopter]:
    return session.exec(select(Adopter)).all()


@router.get("/{adopter_id}", response_model=Adopter)
def get_adopter(adopter_id: UUID, session: Session = Depends(get_session)) -> Adopter:
    adopter = session.get(Adopter, adopter_id)
    if not adopter:
        logger.warning(f"Adopter not found: {adopter_id}")
        raise HTTPException(status_code=404, detail="Adopter not found")
    return adopter


@router.post("/", status_code=201)
def register_adopter(adopter_request: AdopterRequest, session: Session = Depends(get_session)) -> UUID:
    logger.info(f"Incoming adopter registration: {adopter_request.email}")
    return RegisterAdopter(session).execute(
        name=adopter_request.name,
        date_of_birth=adopter_request.date_of_birth,
        email=adopter_request.email,
        phone_number=adopter_request.phone_number,
    )


@router.put("/{adopter_id}", response_model=Adopter)
def update_adopter(adopter_id: UUID, adopter_request: AdopterRequest, session: Session = Depends(get_session)) -> Adopter:
    adopter = session.get(Adopter, adopter_id)
    if not adopter:
        logger.warning(f"Adopter not found for update: {adopter_id}")
        raise HTTPException(status_code=404, detail="Adopter not found")
    adopter.name = adopter_request.name
    adopter.date_of_birth = adopter_request.date_of_birth
    adopter.email = adopter_request.email
    adopter.phone_number = adopter_request.phone_number
    session.add(adopter)
    session.commit()
    session.refresh(adopter)
    logger.info(f"Updated adopter: {adopter_id}")
    return adopter


@router.delete("/{adopter_id}", status_code=204)
def delete_adopter(adopter_id: UUID, session: Session = Depends(get_session)) -> None:
    adopter = session.get(Adopter, adopter_id)
    if not adopter:
        logger.warning(f"Adopter not found for deletion: {adopter_id}")
        raise HTTPException(status_code=404, detail="Adopter not found")
    session.delete(adopter)
    session.commit()
    logger.info(f"Deleted adopter: {adopter_id}")
