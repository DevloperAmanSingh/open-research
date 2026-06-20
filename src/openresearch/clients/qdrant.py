from qdrant_client import QdrantClient

from openresearch.clients.config import QdrantSettings


class QdrantStore:
    def __init__(self, settings: QdrantSettings | None = None) -> None:
        self.settings = settings or QdrantSettings()
        self._client = QdrantClient(url=self.settings.url)

    def healthcheck(self) -> bool:
        self._client.get_collections()
        return True
