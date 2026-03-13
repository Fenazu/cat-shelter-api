from dataclasses import dataclass
from datetime import date
from uuid import UUID

from domain.CatStatus import CatStatus


@dataclass
class Cat:
    id: UUID
    name: str
    date_of_birth: date
    status: CatStatus

    def isAvailable(self) -> bool:
        return self.status == CatStatus.AVAILABLE

    def reserveForAdoption(self) -> None:
        if self.status == CatStatus.AVAILABLE:
            self.status = CatStatus.PENDING_ADOPTION

    def completeAdoption(self) -> None:
        self.status = CatStatus.ADOPTED
