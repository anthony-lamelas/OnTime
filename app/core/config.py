from typing import Optional
from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_PLACEHOLDER_SECRET_KEY = "generate_a_secure_random_string_here_like_openssl_rand_base64_32"

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    ML_API_URL: Optional[str] = None

    @field_validator("SECRET_KEY")
    @classmethod
    def reject_placeholder_secret_key(cls, v: str) -> str:
        if v.strip() == _PLACEHOLDER_SECRET_KEY:
            raise ValueError("SECRET_KEY is still the placeholder from .env.example; set a random value")
        return v

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
