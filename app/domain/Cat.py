from datetime import date
from uuid import UUID

from sqlmodel import Field, SQLModel

from app.domain.CatStatus import CatStatus


class Cat(SQLModel, table=True):
    id: UUID = Field(primary_key=True)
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
