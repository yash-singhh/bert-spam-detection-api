from pydantic import BaseSettings

class Settings(BaseSettings):
    model_path: str = "model/bert_model"
    tokenizer_path: str = "model/tokenizer"
    api_version: str = "v1"

    class Config:
        env_file = ".env"

settings = Settings()