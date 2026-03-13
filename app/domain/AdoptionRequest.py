from dataclasses import dataclass
from uuid import UUID

from app.domain.Adopter import Adopter
from app.domain.AdoptionStatus import AdoptionStatus
from app.domain.Cat import Cat


@dataclass
class AdoptionRequest:
    id: UUID
    status: AdoptionStatus
    cat: Cat
    adopter: Adopter

    def approveRequest(self) -> None:
        self.status = AdoptionStatus.APPROVED

    def rejectRequest(self) -> None:
        self.status = AdoptionStatus.REJECTED

    def pendingRequest(self) -> None:
        self.status = AdoptionStatus.PENDING
