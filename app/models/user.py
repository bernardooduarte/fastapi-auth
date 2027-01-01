from typing import Optional
from datetime import datetime, timezone

from pydantic import NaiveDatetime
from sqlmodel import SQLModel, Field

class UserDB(SQLModel, table=True):
    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, nullable=False, unique=True)
    email: str = Field(index=True, nullable=False, unique=True)
    hashed_password: str = Field(nullable=False)
    is_active: bool = Field(default=True)
    created_at: NaiveDatetime = Field(
        default_factory=lambda: datetime.now(timezone.utc).replace(tzinfo=None)
    )