from typing import Any

from qdrant_client import models

from openresearch.clients.qdrant import QdrantStore
from openresearch.schemas import Chunk

COLLECTION = "chunks"


def ensure_collection(store: QdrantStore, dense_dim: int) -> None:
    client = store._client
    names = {c.name for c in client.get_collections().collections}
    if COLLECTION in names:
        return
    client.create_collection(
        collection_name=COLLECTION,
        vectors_config={
            "dense": models.VectorParams(size=dense_dim, distance=models.Distance.COSINE)
        },
        sparse_vectors_config={"bm25": models.SparseVectorParams()},
    )


def _payload(c: Chunk) -> dict[str, Any]:
    return {
        "paper_id": c.paper_id, "section": c.section, "section_path": c.section_path,
        "page": c.page, "kind": c.kind.value, "text": c.text,
        "bbox": c.bbox.model_dump(), "embed_version": c.embed_version,
    }


def upsert_chunks(
    store: QdrantStore,
    chunks: list[Chunk],
    dense_vectors: list[list[float]],
    sparse_vectors: list[tuple[list[int], list[float]]] | None = None,
) -> None:
    points = []
    for i, c in enumerate(chunks):
        vector: dict[str, Any] = {"dense": dense_vectors[i]}
        if sparse_vectors is not None:
            idx, val = sparse_vectors[i]
            vector["bm25"] = models.SparseVector(indices=idx, values=val)
        points.append(models.PointStruct(id=c.chunk_id, vector=vector, payload=_payload(c)))
    store._client.upsert(collection_name=COLLECTION, points=points)
