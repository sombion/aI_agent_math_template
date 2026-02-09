from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    GIGACHAT_CREDENTIALS: str
    TOKEN_BOT: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
