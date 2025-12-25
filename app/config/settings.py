from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    service_name: str = "ai-chat"
    environment: str = "local"

    db_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5434/ai_chat"

    class Config:
        env_prefix = "AI_CHAT_"


settings = Settings()
