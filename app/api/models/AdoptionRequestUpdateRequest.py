from pydantic import BaseModel

from app.domain.AdoptionStatus import AdoptionStatus


class AdoptionRequestUpdateRequest(BaseModel):
    status: AdoptionStatus
