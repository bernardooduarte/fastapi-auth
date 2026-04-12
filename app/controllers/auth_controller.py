from fastapi import Depends
from app.schemas.user_schemas import UserCreate, UserResponse
from app.services.auth_service import AuthService
from app.dependencies.auth import get_auth_service

class AuthController:

    def __init__(self, auth_service: AuthService = Depends(get_auth_service)):
        self.auth_service = auth_service

    def register(self, data: UserCreate) -> UserResponse:
        user = self.auth_service.register(data)
        return UserResponse(
            id=user.id,
            username=user.username,
            email=user.email,
            is_active=user.is_active,
            created_at=user.created_at,
        )

    def login(self, username: str, password: str) -> dict:
        token = self.auth_service.login(username, password)
        return {"access_token": token, "token_type": "bearer"}