from dataclasses import dataclass
from datetime import date
from uuid import UUID

from domain.Email import Email
from domain.PhoneNumber import PhoneNumber


@dataclass
class Adopter:
    id: UUID
    name: str
    date_of_birth: date
    phone_number: PhoneNumber
    email: Email

    def changeEmail(self, email: Email) -> None:
        self.email = email

    def changePhoneNumber(self, phone_number: PhoneNumber) -> None:
        self.phone_number = phone_number
