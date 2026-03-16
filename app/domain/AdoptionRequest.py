from uuid import UUID

from sqlmodel import Field, Relationship, SQLModel

from app.domain.Adopter import Adopter
from app.domain.AdoptionStatus import AdoptionStatus
from app.domain.Cat import Cat


class AdoptionRequest(SQLModel, table=True):
    id: UUID = Field(primary_key=True)
    status: AdoptionStatus
    cat_id: UUID = Field(foreign_key="cat.id")
    adopter_id: UUID = Field(foreign_key="adopter.id")
    cat: Cat | None = Relationship(back_populates="adoption_requests")
    adopter: Adopter | None = Relationship(back_populates="adoption_requests")

    def approveRequest(self) -> None:
        self.status = AdoptionStatus.APPROVED

    def rejectRequest(self) -> None:
        self.status = AdoptionStatus.REJECTED

    def pendingRequest(self) -> None:
        self.status = AdoptionStatus.PENDING
