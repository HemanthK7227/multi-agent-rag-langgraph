from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    openai_api_key: str = ""
    tavily_api_key: str = ""
    faiss_index_path: str = "data/processed/faiss_index"
    embedding_model: str = "text-embedding-3-small"
    llm_model: str = "gpt-4o"
    top_k_chunks: int = 5
    use_web_search: bool = True
    max_iterations: int = 3

    class Config:
        env_file = ".env"

settings = Settings()
