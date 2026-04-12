from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import init_db

from app.routes import auth

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="FastAPI Auth API",
    description="API de estudo para aprender FastAPI, Swagger (OpenAPI) e modelos Pydantic",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(auth.router)

@app.get("/", tags=["root"])
def read_root():
    return {"message": "FastAPI API"}