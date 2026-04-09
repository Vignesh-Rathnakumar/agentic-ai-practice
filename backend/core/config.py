from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    REDIS_URL: str = "redis://redis:6379"
    OLLAMA_URL: str = "http://ollama:11434"
    DATABASE_URL: str = "postgresql://user:pass@postgres:5432/agents"
    CHROMA_URL: str = "http://chromadb:8001"
    LANGFUSE_HOST: str = "http://langfuse:3000"
    LANGFUSE_PUBLIC_KEY: str = ""
    LANGFUSE_SECRET_KEY: str = ""
    GMAIL_USER: str = ""
    GMAIL_PASSWORD: str = ""

    class Config:
        env_file = ".env"

settings = Settings()
