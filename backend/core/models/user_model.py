from datetime import datetime, timezone
from enum import Enum
from typing import Any

from bson import ObjectId
from pydantic import BaseModel, EmailStr, Field


class UserRole(str, Enum):
    CUSTOMER = "customer"
    ADMIN = "admin"


class UserStatus(str, Enum):
    ACTIVE = "active"
    DISABLED = "disabled"


class UserInDB(BaseModel):
    id: str | None = Field(default=None, alias="_id")
    full_name: str
    email: EmailStr
    phone: str | None = None
    hashed_password: str
    role: UserRole = UserRole.CUSTOMER
    status: UserStatus = UserStatus.ACTIVE
    google_id: str | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    model_config = {
        "populate_by_name": True,
        "json_encoders": {ObjectId: str},
    }


def serialize_user(document: dict[str, Any] | None) -> dict[str, Any] | None:
    if not document:
        return None
    user = document.copy()
    user["_id"] = str(user["_id"])
    return user
