from dataclasses import dataclass
from uuid import UUID


@dataclass
class User:
    id: UUID
    login: str
    password: str

@dataclass
class SignUpRequest:
    login: str
    password: str