from datetime import date

from pydantic import BaseModel


class AdopterRequest(BaseModel):
    name: str
    date_of_birth: date
    email: str
    phone_number: str
