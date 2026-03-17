import logging
from uuid import UUID, uuid4

from sqlmodel import Session

from app.domain.AdoptionRequest import AdoptionRequest
from app.domain.AdoptionStatus import AdoptionStatus
from app.domain.Adopter import Adopter
from app.domain.Cat import Cat

logger = logging.getLogger(__name__)


class CreateAdoptionRequest:
    def __init__(self, session: Session) -> None:
        self.session = session

    def execute(self, cat_id: UUID, adopter_id: UUID) -> UUID:
        cat = self.session.get(Cat, cat_id)
        if not cat:
            logger.warning(f"Cat not found: {cat_id}")
            raise ValueError("Cat not found")
        if not cat.isAvailable():
            logger.warning(f"Cat not available for adoption: {cat_id} - status: {cat.status}")
            raise ValueError("Cat is not available for adoption")

        adopter = self.session.get(Adopter, adopter_id)
        if not adopter:
            logger.warning(f"Adopter not found: {adopter_id}")
            raise ValueError("Adopter not found")

        cat.reserveForAdoption()
        self.session.add(cat)

        adoption_request = AdoptionRequest(
            id=uuid4(),
            status=AdoptionStatus.PENDING,
            cat_id=cat_id,
            adopter_id=adopter_id,
        )
        self.session.add(adoption_request)
        self.session.commit()
        logger.info(f"Created adoption request: {adoption_request.id} - cat: {cat_id} - adopter: {adopter_id}")
        return adoption_request.id
