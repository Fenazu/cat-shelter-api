import logging
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.api.models.AdoptionRequestRequest import AdoptionRequestRequest
from app.api.models.AdoptionRequestUpdateRequest import AdoptionRequestUpdateRequest
from app.application.CreateAdoptionRequest import CreateAdoptionRequest
from app.domain.AdoptionRequest import AdoptionRequest
from app.infrastructure.database import get_session

router = APIRouter(prefix="/adoption-requests")

logger = logging.getLogger(__name__)


@router.get("/", response_model=list[AdoptionRequest])
def list_adoption_requests(session: Session = Depends(get_session)) -> list[AdoptionRequest]:
    return session.exec(select(AdoptionRequest)).all()


@router.get("/{adoption_request_id}", response_model=AdoptionRequest)
def get_adoption_request(adoption_request_id: UUID, session: Session = Depends(get_session)) -> AdoptionRequest:
    adoption_request = session.get(AdoptionRequest, adoption_request_id)
    if not adoption_request:
        logger.warning(f"Adoption request not found: {adoption_request_id}")
        raise HTTPException(status_code=404, detail="Adoption request not found")
    return adoption_request


@router.post("/", status_code=201)
def create_adoption_request(adoption_request: AdoptionRequestRequest, session: Session = Depends(get_session)) -> UUID:
    try:
        return CreateAdoptionRequest(session).execute(
            cat_id=adoption_request.cat_id,
            adopter_id=adoption_request.adopter_id,
        )
    except ValueError as e:
        logger.warning(f"Invalid adoption request: {e}")
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{adoption_request_id}", response_model=AdoptionRequest)
def update_adoption_request(adoption_request_id: UUID, update_request: AdoptionRequestUpdateRequest, session: Session = Depends(get_session)) -> AdoptionRequest:
    adoption_request = session.get(AdoptionRequest, adoption_request_id)
    if not adoption_request:
        logger.warning(f"Adoption request not found for update: {adoption_request_id}")
        raise HTTPException(status_code=404, detail="Adoption request not found")
    adoption_request.status = update_request.status
    session.add(adoption_request)
    session.commit()
    session.refresh(adoption_request)
    logger.info(f"Updated adoption request: {adoption_request_id} - status: {update_request.status}")
    return adoption_request


@router.delete("/{adoption_request_id}", status_code=204)
def delete_adoption_request(adoption_request_id: UUID, session: Session = Depends(get_session)) -> None:
    adoption_request = session.get(AdoptionRequest, adoption_request_id)
    if not adoption_request:
        logger.warning(f"Adoption request not found for deletion: {adoption_request_id}")
        raise HTTPException(status_code=404, detail="Adoption request not found")
    session.delete(adoption_request)
    session.commit()
    logger.info(f"Deleted adoption request: {adoption_request_id}")
