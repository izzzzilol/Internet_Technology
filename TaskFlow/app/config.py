from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    postgres_db: str = "taskflow_db"
    postgres_user: str = "taskflow_user"
    postgres_password: str = "change_me"

    database_url: str = (
        "postgresql+psycopg://taskflow_user:change_me@db:5432/taskflow_db"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()