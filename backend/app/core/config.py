from pydantic_settings import BaseSettings  # or pydantic.BaseSettings if v1.x

class Settings(BaseSettings):
    openai_api_key: str

    class Config:
        env_file = ".env"

settings = Settings()
