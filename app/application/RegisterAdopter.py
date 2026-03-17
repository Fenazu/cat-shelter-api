import logging
from datetime import date
from uuid import UUID, uuid4

from sqlmodel import Session

from app.domain.Adopter import Adopter

logger = logging.getLogger(__name__)


class RegisterAdopter:
    def __init__(self, session: Session) -> None:
        self.session = session

    def execute(self, name: str, date_of_birth: date, email: str, phone_number: str) -> UUID:
        adopter = Adopter(
            id=uuid4(),
            name=name,
            date_of_birth=date_of_birth,
            email=email,
            phone_number=phone_number,
        )
        self.session.add(adopter)
        self.session.commit()
        logger.info(f"Registered new adopter: {adopter.id} - {email}")
        return adopter.id
