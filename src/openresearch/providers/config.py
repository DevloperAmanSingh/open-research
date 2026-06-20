from pydantic_settings import BaseSettings, SettingsConfigDict


class LLMSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="OPENRESEARCH_LLM__")
    synthesis: str = "anthropic/claude-opus-4-8"
    router: str = "anthropic/claude-haiku-4-5-20251001"
    extractor: str = "anthropic/claude-opus-4-8"
    critic: str = "anthropic/claude-haiku-4-5-20251001"
    cypher: str = "anthropic/claude-opus-4-8"

    def model_for(self, role: str) -> str:
        models = self.model_dump()
        if role not in models:
            raise KeyError(f"unknown LLM role: {role!r}")
        return str(models[role])


class EmbedSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="OPENRESEARCH_EMBED__")
    model: str = "BAAI/bge-base-en-v1.5"
    device: str = "auto"


class RerankSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="OPENRESEARCH_RERANK__")
    model: str = "BAAI/bge-reranker-base"
    device: str = "auto"


def resolve_device(pref: str) -> str:
    """Map 'auto' to the best available torch device; pass through explicit values."""
    if pref != "auto":
        return pref
    try:
        import torch
    except ImportError:
        return "cpu"
    if torch.backends.mps.is_available():
        return "mps"
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"
