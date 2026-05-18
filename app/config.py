from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Temirov Nurbek — Music Playlist API"
    APP_VERSION: str = "2.0.0"
    DEBUG: bool = False

    # Localda SQLite ishlaydi. Renderda DATABASE_URL PostgreSQL bo'ladi.
    DATABASE_URL: str = "sqlite:///./music_playlist.db"

    SECRET_KEY: str = "change-this-secret-key-in-render-env"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
