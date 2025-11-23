# backend/config.py
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, AliasChoices

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)

    APP_NAME: str = "Nova AI Lifestyle Mall"
    APP_VERSION: str = "1.0.0"

    ALLOWED_ORIGINS: str = "http://localhost:3000,https://localhost:3000"
    DEBUG: bool = Field(default=False, validation_alias=AliasChoices("DEBUG", "debug"))
    UPLOADS_DIR: str = "uploads"

    # AliExpress (support both ALI_* and AE_*)
    ALI_API_BASE: Optional[str] = Field(default=None,
        validation_alias=AliasChoices("ALI_API_BASE","AE_BASE_URL","ali_api_base","ae_base_url"))
    ALI_APP_KEY: Optional[str] = Field(default=None,
        validation_alias=AliasChoices("ALI_APP_KEY","AE_APP_KEY","ali_app_key","ae_app_key"))
    ALI_APP_SECRET: Optional[str] = Field(default=None,
        validation_alias=AliasChoices("ALI_APP_SECRET","AE_APP_SECRET","ali_app_secret","ae_app_secret"))
    ALI_REDIRECT_URI: Optional[str] = Field(default=None,
        validation_alias=AliasChoices("ALI_REDIRECT_URI","AE_REDIRECT_URI","ali_redirect_uri","ae_redirect_uri"))

settings = Settings()
