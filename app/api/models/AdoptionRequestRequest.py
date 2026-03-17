from uuid import UUID

from pydantic import BaseModel


class AdoptionRequestRequest(BaseModel):
    cat_id: UUID
    adopter_id: UUID
