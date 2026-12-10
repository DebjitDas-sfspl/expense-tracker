
from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.user import UserCreate, UserResponse

from app.application.use_cases.register_user import (
    RegisterUserUseCase
)

from app.api.dependencies import get_register_user_use_case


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
