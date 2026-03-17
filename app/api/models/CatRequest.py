from datetime import date

from pydantic import BaseModel


class CatRequest(BaseModel):
    name: str
    date_of_birth: date
