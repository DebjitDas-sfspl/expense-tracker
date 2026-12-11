
from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.user import UserCreate, UserResponse

from app.application.use_cases.register_user import (
    RegisterUserUseCase
)

from app.api.dependencies import (
    get_register_user_use_case,
    get_current_user,
    get_login_user_use_case
)
from app.domain.entities.user import User
from fastapi.security import OAuth2PasswordRequestForm
from app.api.dependencies import get_login_user_use_case
from app.application.use_cases.login_user import LoginUserUseCase


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    user: UserCreate,
    use_case: RegisterUserUseCase = Depends(
        get_register_user_use_case
    )
):

    try:
        return use_case.execute(
            email=str(user.email).lower(),
            password=user.password
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )
@router.post("/login")
def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    use_case: LoginUserUseCase = Depends(
        get_login_user_use_case
    )
):

    try:
        access_token = use_case.execute(
            email=form_data.username.lower(),
            password=form_data.password
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )
@router.get("/me")
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "is_active": current_user.is_active
    }