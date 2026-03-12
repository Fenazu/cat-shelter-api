from enum import Enum


class CatStatus(Enum):
    AVAILABLE = ("AVAILABLE",)
    ADOPTED = ("ADOPTED",)
    PENDING_ADOPTION = "PENDING_ADOPTION"
