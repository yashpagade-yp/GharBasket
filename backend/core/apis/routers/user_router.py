from fastapi import APIRouter, Depends

from commons.auth import get_token_payload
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
from core.controllers import user_controller
from core.database.database import get_db
from core.exceptions import bad_request

router = APIRouter(prefix="/users", tags=["Users"])


def require_database():
    db = get_db()
    if db is None:
        raise bad_request("Database connection is not available.")
    return db


@router.post("/signup", response_model=AuthResponse, status_code=201)
async def signup(
    payload: UserSignupRequest,
    db=Depends(require_database),
) -> AuthResponse:
    return await user_controller.signup_user(db, payload)


@router.post("/signin", response_model=AuthResponse)
async def signin(
    payload: UserSigninRequest,
    db=Depends(require_database),
) -> AuthResponse:
    return await user_controller.signin_user(db, payload)


@router.get("/me", response_model=UserResponse)
async def me(
    token_payload=Depends(get_token_payload),
    db=Depends(require_database),
) -> UserResponse:
    return await user_controller.get_current_user(db, token_payload["sub"])


@router.post("/forgot-password", response_model=MessageResponse)
async def forgot_password(
    payload: ForgotPasswordRequest,
    db=Depends(require_database),
) -> MessageResponse:
    return await user_controller.forgot_password(db, payload)


@router.post("/reset-password", response_model=MessageResponse)
async def reset_password(
    payload: ResetPasswordRequest,
    db=Depends(require_database),
) -> MessageResponse:
    return await user_controller.reset_password(db, payload)
