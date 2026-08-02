from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class BaseConfig(BaseSettings):
    """Base configuration."""
    APP_NAME: str = "Frankie"
    APP_ENV: str
    SECRET_KEY: str = "insecure-default-change-me"
    DEBUG: bool = False
    TESTING: bool = False
    WTF_CSRF_ENABLED: bool = True
    LOCAL_DB_PORT: str
    
    SQLALCHEMY_DATABASE_URI: str = "sqlite:///app.db"

    ADMIN_USERNAME: str = "admin"
    ADMIN_EMAIL: str = "admin@example.com"
    ADMIN_PASSWORD: str = "insecure-default-change-me"

    model_config = SettingsConfigDict(extra="ignore", env_file=".env")


class DevelopmentConfig(BaseConfig):
    """Development configuration."""
    DEBUG: bool = True


class TestingConfig(BaseConfig):
    """Testing configuration."""
    TESTING: bool = True
    WTF_CSRF_ENABLED: bool = False


class ProductionConfig(BaseConfig):
    """Production configuration."""
    
    @model_validator(mode="after")
    def forbid_insecure_defaults(self) -> "ProductionConfig":
        if self.SECRET_KEY == "insecure-default-change-me":
            raise ValueError("SECRET_KEY must be set via env in production")
        if self.ADMIN_PASSWORD == "insecure-default-change-me":
            raise ValueError("ADMIN_PASSWORD must be set via env in production")
        return self


_CONFIG_MAP = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def get_config(mode: str) -> BaseConfig:
    try:
        config_cls = _CONFIG_MAP[mode]
    except KeyError:
        raise ValueError(f"Unknown APP_ENV: {mode!r}. Must be one of {list(_CONFIG_MAP)}")
    return config_cls()
