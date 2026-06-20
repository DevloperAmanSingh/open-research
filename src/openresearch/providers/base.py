from typing import Protocol

Message = dict[str, str]


class LLM(Protocol):
    async def acomplete(self, role: str, messages: list[Message], **kwargs: object) -> str: ...


class Embedder(Protocol):
    def embed(self, texts: list[str]) -> list[list[float]]: ...


class Reranker(Protocol):
    def rerank(self, query: str, docs: list[str], top_k: int) -> list[tuple[int, float]]: ...
