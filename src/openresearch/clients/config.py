from pydantic_settings import BaseSettings, SettingsConfigDict


class QdrantSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="OPENRESEARCH_QDRANT__")
    url: str = "http://localhost:6333"


class Neo4jSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="OPENRESEARCH_NEO4J__")
    uri: str = "bolt://localhost:7687"
    user: str = "neo4j"
    password: str = "password123"


class OpenAlexSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="OPENRESEARCH_OPENALEX__")
    base_url: str = "https://api.openalex.org"
    mailto: str = ""
