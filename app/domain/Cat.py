from datetime import date
from uuid import UUID

from domain.CatStatus import CatStatus


class Cat:
    def __init__(
        self, id: UUID, name: str, date_of_birth: date, status: CatStatus
    ) -> None:

        self.id = id
        self.name = name
        self.date_of_birth = date_of_birth
        self.status = status

    def isAvailable(self) -> bool:

        return self.status == CatStatus.AVAILABLE

    def reserveForAdoption(self) -> None:
        if self.status == CatStatus.AVAILABLE:
            self.status = CatStatus.PENDING_ADOPTION

    def completeAdoption(self) -> None:
        self.status = CatStatus.ADOPTED
