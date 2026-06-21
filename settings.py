from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    db_uri: str = Field(
        "postgres://user:pass@localhost:5432/todo", alias="DATABASE_URL"
    )
    db_user: str
    db_password: str
    db_name: str
    db_host: str
    db_port: int

    db_external_port: int
    external_db_uri: str = Field(alias="EDB_URI")

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
