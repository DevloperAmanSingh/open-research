from openresearch.providers.config import EmbedSettings, RerankSettings, resolve_device


class LocalEmbedder:
    def __init__(self, settings: EmbedSettings | None = None) -> None:
        from sentence_transformers import SentenceTransformer

        self.settings = settings or EmbedSettings()
        device = resolve_device(self.settings.device)
        self._model = SentenceTransformer(self.settings.model, device=device)

    def embed(self, texts: list[str]) -> list[list[float]]:
        vecs = self._model.encode(texts, normalize_embeddings=True)
        return [v.tolist() for v in vecs]


class LocalReranker:
    def __init__(self, settings: RerankSettings | None = None) -> None:
        from sentence_transformers import CrossEncoder

        self.settings = settings or RerankSettings()
        device = resolve_device(self.settings.device)
        self._model = CrossEncoder(self.settings.model, device=device)

    def rerank(self, query: str, docs: list[str], top_k: int) -> list[tuple[int, float]]:
        scores = self._model.predict([(query, d) for d in docs])
        ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)
        return [(i, float(s)) for i, s in ranked[:top_k]]
