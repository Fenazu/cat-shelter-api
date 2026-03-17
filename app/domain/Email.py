from dataclasses import dataclass


@dataclass(frozen=True)  # for immutability, since is a value object
class Email:
    address: str
