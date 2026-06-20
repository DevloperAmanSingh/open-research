import pytest


@pytest.mark.integration
def test_ensure_collection_and_upsert():
    from openresearch.clients.qdrant import QdrantStore
    from openresearch.ingestion.qdrant_writer import COLLECTION, ensure_collection, upsert_chunks
    from openresearch.schemas import BBox, Chunk, ChunkKind

    store = QdrantStore()
    ensure_collection(store, dense_dim=4)
    c = Chunk(chunk_id="123e4567-e89b-12d3-a456-426614174000", paper_id="p1",
              section="R", section_path="r", page=1, bbox=BBox(x0=0, y0=0, x1=1, y1=1),
              text="x", kind=ChunkKind.text, embed_version="bge")
    upsert_chunks(store, [c], [[0.1, 0.2, 0.3, 0.4]])
    assert COLLECTION in {col.name for col in store._client.get_collections().collections}
