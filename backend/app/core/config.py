from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str = "b729f86d1dc0d1ead99a5e0d850bef16e32c56a2a9f332f965c67f62db095911"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ALGORITHM: str = "HS256"

    class Config:
        case_sensitive = True

settings = Settings()