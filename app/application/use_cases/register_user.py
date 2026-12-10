
from app.application.ports.user_repository import UserRepository
from app.core.security import hash_password
from app.domain.entities.user import User


class RegisterUserUseCase:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(
        self,
        email: str,
        password: str
    ) -> User:

        # Check whether email already exists
        existing_user = self.repository.get_by_email(email)

        if existing_user is not None:
            raise ValueError("Email already registered")

        # Hash password
        hashed_password = hash_password(password)

        # Save user
        return self.repository.create(
            email=email,
            hashed_password=hashed_password
        )
