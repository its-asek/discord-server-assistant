from pathlib import Path

from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


class MainConfig(BaseSettings):
    DISCORD_BOT_TOKEN: str
    BOT_PREFIX: str
    DOWNLOAD_IMAGES: bool = False

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int = 5432
    POSTGRES_SCHEME: str
    POSTGRES_DB: str
    ALEMBIC_DB_SCHEME: str
    DB_ECHO: bool = False

    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent.parent.parent.resolve().absolute() / ".env"
    )

    def get_db_url(self):
        return f"{self.POSTGRES_SCHEME}://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

    def get_db_url_for_alembic(self):
        return f"{self.ALEMBIC_DB_SCHEME}://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"


main_config = MainConfig()
