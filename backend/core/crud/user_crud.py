from datetime import datetime, timezone
from secrets import token_urlsafe
from typing import Any

from bson import ObjectId
from pymongo import ASCENDING

from commons.auth import hash_password
from core.models.user_model import UserRole, UserStatus, serialize_user

USERS_COLLECTION = "users"


async def ensure_user_indexes(db: Any) -> None:
    await db[USERS_COLLECTION].create_index(
        [("email", ASCENDING)],
        unique=True,
        name="unique_user_email",
    )
    await db[USERS_COLLECTION].create_index(
        [("reset_password_token", ASCENDING)],
        sparse=True,
        name="reset_password_token",
    )


async def get_user_by_email(db: Any, email: str) -> dict[str, Any] | None:
    document = await db[USERS_COLLECTION].find_one({"email": email.lower()})
    return serialize_user(document)


async def get_user_by_id(db: Any, user_id: str) -> dict[str, Any] | None:
    if not ObjectId.is_valid(user_id):
        return None
    document = await db[USERS_COLLECTION].find_one({"_id": ObjectId(user_id)})
    return serialize_user(document)


async def create_user(
    db: Any,
    *,
    full_name: str,
    email: str,
    password: str,
    phone: str | None = None,
    role: UserRole = UserRole.CUSTOMER,
) -> dict[str, Any]:
    now = datetime.now(timezone.utc)
    user = {
        "full_name": full_name.strip(),
        "email": email.lower(),
        "phone": phone,
        "hashed_password": hash_password(password),
        "role": role.value,
        "status": UserStatus.ACTIVE.value,
        "created_at": now,
        "updated_at": now,
    }
    result = await db[USERS_COLLECTION].insert_one(user)
    return await get_user_by_id(db, str(result.inserted_id))


async def set_password_reset_token(db: Any, email: str) -> str | None:
    reset_token = token_urlsafe(32)
    result = await db[USERS_COLLECTION].update_one(
        {"email": email.lower(), "status": UserStatus.ACTIVE.value},
        {
            "$set": {
                "reset_password_token": reset_token,
                "reset_password_requested_at": datetime.now(timezone.utc),
                "updated_at": datetime.now(timezone.utc),
            }
        },
    )
    if result.matched_count == 0:
        return None
    return reset_token


async def reset_password(db: Any, token: str, new_password: str) -> bool:
    result = await db[USERS_COLLECTION].update_one(
        {"reset_password_token": token, "status": UserStatus.ACTIVE.value},
        {
            "$set": {
                "hashed_password": hash_password(new_password),
                "updated_at": datetime.now(timezone.utc),
            },
            "$unset": {
                "reset_password_token": "",
                "reset_password_requested_at": "",
            },
        },
    )
    return result.modified_count == 1
