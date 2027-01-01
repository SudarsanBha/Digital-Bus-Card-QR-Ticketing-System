from enum import StrEnum


class UserRole(StrEnum):
    PASSENGER = "passenger"
    INSPECTOR = "inspector"
    ADMIN = "admin"