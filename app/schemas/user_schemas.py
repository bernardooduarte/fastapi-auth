from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class UserCreate(BaseModel):
    model_config = {
        "json_schema_extra": {
            "example": {
                "username": "bernardooduarte",
                "email": "bernardo@teste.com",
                "password": "senhaSegura123"
            }
        }
    }

    username: str = Field(..., description="Nome de usuário")
    email: EmailStr = Field(..., description="E-mail do usuário")
    password: str = Field(..., description="Senha em texto puro")

class UserResponse(BaseModel):
    model_config = {
        "json_schema_extra": {
            "example": {
                "id": 1,
                "username": "bernardooduarte",
                "email": "bernardo@teste.com",
                "is_active": True,
                "created_at": "2026-01-01T00:00:00"
            }
        }
    }

    id: int = Field(..., description="Identificador do usuário")
    username: str = Field(..., description="Nome de usuário")
    email: EmailStr = Field(..., description="E-mail do usuário")
    is_active: bool = Field(..., description="Status da conta")
    created_at: datetime = Field(..., description="Data de criação da conta")