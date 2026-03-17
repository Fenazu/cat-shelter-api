import logging
from datetime import date
from uuid import UUID, uuid4

from sqlmodel import Session

from app.domain.Cat import Cat
from app.domain.CatStatus import CatStatus

logger = logging.getLogger(__name__)


class RegisterCat:
    def __init__(self, session: Session) -> None:
        self.session = session

    def execute(self, name: str, date_of_birth: date) -> UUID:
        cat = Cat(
            id=uuid4(),
            name=name,
            date_of_birth=date_of_birth,
            status=CatStatus.AVAILABLE,
        )
        self.session.add(cat)
        self.session.commit()
        logger.info(f"Registered new cat: {cat.id} - {name}")
        return cat.id
