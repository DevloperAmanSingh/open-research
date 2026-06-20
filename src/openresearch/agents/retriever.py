from typing import Any

from qdrant_client import models

from openresearch.clients.qdrant import QdrantStore
from openresearch.ingestion.qdrant_writer import COLLECTION
from openresearch.providers.local_models import LocalEmbedder
from openresearch.schemas import BBox, Chunk, ChunkKind


def _to_chunk(point: Any) -> Chunk:
    p = point.payload
    return Chunk(
        chunk_id=str(point.id), paper_id=p["paper_id"], section=p["section"],
        section_path=p["section_path"], page=p["page"], bbox=BBox(**p["bbox"]),
        text=p["text"], kind=ChunkKind(p["kind"]), embed_version=p.get("embed_version"),
    )


def search(
    query: str,
    *,
    paper_id: str | None = None,
    top_k: int = 6,
    store: QdrantStore | None = None,
    embedder: LocalEmbedder | None = None,
) -> list[Chunk]:
    store = store or QdrantStore()
    embedder = embedder or LocalEmbedder()
    qvec = embedder.embed([query])[0]
    flt = None
    if paper_id:
        flt = models.Filter(must=[models.FieldCondition(
            key="paper_id", match=models.MatchValue(value=paper_id))])
    res = store._client.query_points(
        collection_name=COLLECTION, query=qvec, using="dense",
        query_filter=flt, limit=top_k,
    )
    return [_to_chunk(h) for h in res.points]
