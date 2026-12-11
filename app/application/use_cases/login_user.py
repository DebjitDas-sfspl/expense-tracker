
from app.application.ports.user_repository import UserRepository
from app.core.security import verify_password, create_access_token


class LoginUserUseCase:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(self, email: str, password: str) -> str:

        user = self.repository.get_by_email(email)

        if user is None:
            raise ValueError("Invalid email or password")

        if not user.is_active:
            raise ValueError("User account is inactive")

        if not verify_password(
            password,
            user.hashed_password
        ):
            raise ValueError("Invalid email or password")

        access_token = create_access_token(
            {"sub": str(user.id)}
        )

        return access_token
