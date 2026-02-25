
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    base_url: str
    api_key: str
    code_writer_llm: str
    reflector_llm: str
    critic_llm: str
    bcfr_critic: str
    judje_llm: str
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()