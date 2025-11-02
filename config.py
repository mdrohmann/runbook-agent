"""Configuration settings for the Runbook MCP Server."""
from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # OpenAI Configuration
    openai_api_key: str
    embedding_model: str = "text-embedding-3-small"
    llm_model: str = "gpt-4-turbo-preview"
    
    # Paths
    runbooks_path: str = "./runbooks"
    chroma_db_path: str = "./chroma_db"
    
    # Vector Store Configuration
    collection_name: str = "runbooks"
    chunk_size: int = 1000
    chunk_overlap: int = 200
    
    # RAG Configuration
    retrieval_k: int = 5  # Number of chunks to retrieve
    temperature: float = 0.0  # LLM temperature for consistent answers
    
    # Server Configuration
    server_name: str = "runbook-agent"
    server_version: str = "0.1.0"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()
