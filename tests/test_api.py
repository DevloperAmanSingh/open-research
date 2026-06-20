from fastapi.testclient import TestClient

from openresearch.api import app as app_mod
from openresearch.schemas import AnswerCitation, BBox, Chunk, ChunkKind

CID = "123e4567-e89b-12d3-a456-426614174000"


def test_query_endpoint(monkeypatch):
    chunk = Chunk(chunk_id=CID, paper_id="p1", section="R", section_path="r", page=2,
                  bbox=BBox(x0=0, y0=0, x1=1, y1=1), text="x", kind=ChunkKind.text)
    monkeypatch.setattr(app_mod.retriever, "search", lambda *a, **k: [chunk])

    async def fake_syn(q, chunks, **k):  # type: ignore[no-untyped-def]
        return "ans", [AnswerCitation(paper_id="p1", chunk_id=CID, page=2)]

    monkeypatch.setattr(app_mod.synthesis, "synthesize", fake_syn)

    client = TestClient(app_mod.app)
    resp = client.post("/query", json={"query": "hi"})
    assert resp.status_code == 200
    body = resp.json()
    assert body["answer"] == "ans"
    assert body["route"]["route"] == "local"
    assert body["citations"][0]["chunk_id"] == CID
