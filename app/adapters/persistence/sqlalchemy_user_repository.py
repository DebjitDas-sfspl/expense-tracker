
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.application.ports.user_repository import UserRepository
from app.domain.entities.user import User as DomainUser
from app.models.users import User as UserModel


class SQLAlchemyUserRepository(UserRepository):

    def __init__(self, db: Session):
        self.db = db

    @staticmethod
    def _to_domain(db_user: UserModel) -> DomainUser:
        return DomainUser(
            id=db_user.id,
            email=db_user.email,
            is_active=db_user.is_active,
            hashed_password=db_user.hashed_password
        )

    def get_by_email(self, email: str) -> DomainUser | None:

        statement = select(UserModel).where(
            UserModel.email == email
        )

        db_user = self.db.scalars(statement).first()

        if db_user is None:
            return None

        return self._to_domain(db_user)

    def get_by_id(self, user_id: int) -> DomainUser | None:

        db_user = self.db.get(UserModel, user_id)

        if db_user is None:
            return None

        return self._to_domain(db_user)

    def create(
        self,
        email: str,
        hashed_password: str
    ) -> DomainUser:

        db_user = UserModel(
            email=email,
            hashed_password=hashed_password
        )

        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)

        return self._to_domain(db_user)
