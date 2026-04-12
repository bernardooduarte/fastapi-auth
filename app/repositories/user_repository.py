from typing import List, Optional
from sqlmodel import Session, select
from app.models.user import UserDB
from app.repositories.base import Repository

class UserRepository(Repository[UserDB]):

    def __init__(self, session: Session):
        self.session = session

    def _to_domain(self, db_obj: UserDB) -> UserDB:
        return UserDB(
            id=db_obj.id,
            username=db_obj.username,
            email=db_obj.email,
            hashed_password=db_obj.hashed_password,
            is_active=db_obj.is_active,
            created_at=db_obj.created_at,
        )

    def get(self, id: int) -> Optional[UserDB]:
        db_obj = self.session.get(UserDB, id)
        if not db_obj:
            return None
        return self._to_domain(db_obj)

    def get_all(self) -> List[UserDB]:
        rows = self.session.exec(select(UserDB)).all()
        return [self._to_domain(row) for row in rows]

    def add(self, obj: UserDB) -> UserDB:
        self.session.add(obj)
        self.session.commit()
        self.session.refresh(obj)
        return self._to_domain(obj)

    def update(self, obj: UserDB) -> UserDB:
        db_obj = self.session.get(UserDB, obj.id)
        if not db_obj:
            raise ValueError("User not found")
        db_obj.username = obj.username
        db_obj.email = obj.email
        db_obj.hashed_password = obj.hashed_password
        self.session.add(db_obj)
        self.session.commit()
        self.session.refresh(db_obj)
        return self._to_domain(db_obj)

    def delete(self, id: int) -> None:
        db_obj = self.session.get(UserDB, id)
        if not db_obj:
            raise ValueError("User not found")
        self.session.delete(db_obj)
        self.session.commit()

    def get_by_username(self, username: str) -> Optional[UserDB]:
        db_obj = self.session.exec(
            select(UserDB).where(UserDB.username == username)
        ).first()
        return self._to_domain(db_obj) if db_obj else None

    def get_by_email(self, email: str) -> Optional[UserDB]:
        db_obj = self.session.exec(
            select(UserDB).where(UserDB.email == email)
        ).first()
        return self._to_domain(db_obj) if db_obj else None