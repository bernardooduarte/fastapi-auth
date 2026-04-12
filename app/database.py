from sqlalchemy import text
from sqlmodel import SQLModel, Session, create_engine
from app.config import DATABASE_URL

DATABASE_NAME = "fastapi_api"
ADMIN_DATABASE_URL = DATABASE_URL.rsplit("/", 1)[0] + "/postgres"

engine = create_engine(DATABASE_URL, echo=True, pool_pre_ping=True)

def _ensure_database_exists() -> None:
    admin_engine = create_engine(ADMIN_DATABASE_URL, isolation_level="AUTOCOMMIT")
    try:
        with admin_engine.connect() as connection:
            result = connection.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :name"),
                {"name": DATABASE_NAME},
            ).scalar()
            if not result:
                connection.execute(text(f'CREATE DATABASE "{DATABASE_NAME}"'))
    finally:
        admin_engine.dispose()

def get_session():
    with Session(engine) as session:
        yield session

def init_db():
    from app.models.user import UserDB
    _ensure_database_exists()
    SQLModel.metadata.create_all(engine)