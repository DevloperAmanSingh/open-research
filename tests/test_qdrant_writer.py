from openresearch.ingestion.qdrant_writer import _payload, upsert_chunks
from openresearch.schemas import BBox, Chunk, ChunkKind

CID = "123e4567-e89b-12d3-a456-426614174000"


def _chunk(cid: str) -> Chunk:
    return Chunk(chunk_id=cid, paper_id="p1", section="Results", section_path="results",
                 page=3, bbox=BBox(x0=0, y0=0, x1=1, y1=1), text="x",
                 kind=ChunkKind.text, embed_version="bge")


def test_payload_has_join_fields():
    p = _payload(_chunk(CID))
    assert p["paper_id"] == "p1" and p["page"] == 3 and p["kind"] == "text"
    assert p["bbox"]["x1"] == 1


def test_upsert_builds_one_point_per_chunk():
    captured: dict[str, object] = {}

    class FakeClient:
        def upsert(self, collection_name: str, points: list) -> None:  # type: ignore[type-arg]
            captured["n"] = len(points)
            captured["id0"] = points[0].id

    class FakeStore:
        _client = FakeClient()

    chunks = [_chunk(CID)]
    upsert_chunks(FakeStore(), chunks, [[0.1, 0.2]])  # type: ignore[arg-type]
    assert captured["n"] == 1
    assert captured["id0"] == CID
