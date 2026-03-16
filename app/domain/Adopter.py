from datetime import date
from uuid import UUID

from sqlmodel import Field, SQLModel

from app.domain.Email import Email
from app.domain.PhoneNumber import PhoneNumber


class Adopter(SQLModel, table=True):
    id: UUID = Field(primary_key=True)
    name: str
    date_of_birth: date
    phone_number: str
    email: str

    def changeEmail(self, email: Email) -> None:
        self.email = email.address

    def changePhoneNumber(self, phone_number: PhoneNumber) -> None:
        self.phone_number = phone_number.number
