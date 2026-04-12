from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.controllers.auth_controller import AuthController
from app.schemas.user_schemas import UserCreate, UserResponse
from app.dependencies.auth import get_auth_service
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])

def get_controller(auth_service: AuthService = Depends(get_auth_service)) -> AuthController:
    return AuthController(auth_service=auth_service)

@router.post("/register", response_model=UserResponse, status_code=201)
def register(
    data: UserCreate,
    controller: AuthController = Depends(get_controller),
):
    return controller.register(data)

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    controller: AuthController = Depends(get_controller),
):
    return controller.login(form_data.username, form_data.password)