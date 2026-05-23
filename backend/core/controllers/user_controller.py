from typing import Any

from commons.auth import create_access_token, verify_password
from core.apis.schemas.request.user_request import (
    ForgotPasswordRequest,
    ResetPasswordRequest,
    UserSigninRequest,
    UserSignupRequest,
)
from core.apis.schemas.response.user_response import (
    AuthResponse,
    MessageResponse,
    UserResponse,
)
from core.crud import user_crud
from core.exceptions import bad_request, not_found, unauthorized
from core.models.user_model import UserStatus


def build_user_response(user: dict[str, Any]) -> UserResponse:
    return UserResponse(
        id=user["_id"],
        full_name=user["full_name"],
        email=user["email"],
        phone=user.get("phone"),
        role=user["role"],
        status=user["status"],
        created_at=user["created_at"],
    )


async def signup_user(db: Any, payload: UserSignupRequest) -> AuthResponse:
    existing_user = await user_crud.get_user_by_email(db, payload.email)
    if existing_user:
        raise bad_request("An account with this email already exists.")

    user = await user_crud.create_user(
        db,
        full_name=payload.full_name,
        email=payload.email,
        password=payload.password,
        phone=payload.phone,
    )
    access_token = create_access_token(
        user["_id"],
        {"role": user["role"], "email": user["email"]},
    )
    return AuthResponse(access_token=access_token, user=build_user_response(user))


async def signin_user(db: Any, payload: UserSigninRequest) -> AuthResponse:
    user = await user_crud.get_user_by_email(db, payload.email)
    if not user or not verify_password(payload.password, user["hashed_password"]):
        raise unauthorized("Invalid email or password.")

    if user["status"] != UserStatus.ACTIVE.value:
        raise unauthorized("This account is not active.")

    access_token = create_access_token(
        user["_id"],
        {"role": user["role"], "email": user["email"]},
    )
    return AuthResponse(access_token=access_token, user=build_user_response(user))


async def get_current_user(db: Any, user_id: str) -> UserResponse:
    user = await user_crud.get_user_by_id(db, user_id)
    if not user:
        raise unauthorized()
    return build_user_response(user)


async def forgot_password(
    db: Any,
    payload: ForgotPasswordRequest,
) -> MessageResponse:
    reset_token = await user_crud.set_password_reset_token(db, payload.email)
    if not reset_token:
        return MessageResponse(
            message="If the email exists, password reset instructions will be sent."
        )

    # Email delivery is intentionally deferred until mail provider config is added.
    return MessageResponse(
        message=(
            "Password reset token generated. Email delivery will be connected in a "
            "later backend phase."
        )
    )


async def reset_password(
    db: Any,
    payload: ResetPasswordRequest,
) -> MessageResponse:
    was_reset = await user_crud.reset_password(db, payload.token, payload.new_password)
    if not was_reset:
        raise not_found("Invalid or expired password reset token.")
    return MessageResponse(message="Password reset successfully.")
