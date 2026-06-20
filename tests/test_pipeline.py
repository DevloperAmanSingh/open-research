from openresearch.ingestion import pipeline as pl
from openresearch.ingestion.manifest import PaperManifest
from openresearch.ingestion.types import ParsedDoc, ParsedElement
from openresearch.schemas import BBox, ChunkKind


def test_pipeline_is_idempotent(tmp_path, monkeypatch):
    calls = {"parse": 0}

    def fake_parse(self, path, doi=None):  # type: ignore[no-untyped-def]
        calls["parse"] += 1
        return ParsedDoc(title="t", elements=[ParsedElement(
            kind=ChunkKind.text, text="hello world", page=1,
            bbox=BBox(x0=0, y0=0, x1=1, y1=1), section="Body", section_path="body")])

    monkeypatch.setattr(pl.DoclingParser, "parse", fake_parse)
    monkeypatch.setattr(pl.qdrant_writer, "ensure_collection", lambda *a, **k: None)
    monkeypatch.setattr(pl.qdrant_writer, "upsert_chunks", lambda *a, **k: None)

    class FakeEmbedder:
        def embed(self, texts: list[str]) -> list[list[float]]:
            return [[0.1] * 8 for _ in texts]

    class FakeStore:
        pass

    pdf = tmp_path / "x.pdf"
    pdf.write_bytes(b"%PDF-1.4 fake")
    man = PaperManifest(str(tmp_path / "m.db"))

    p1 = pl.ingest_pdf(str(pdf), store=FakeStore(), manifest=man,  # type: ignore[arg-type]
                       embedder=FakeEmbedder())  # type: ignore[arg-type]
    p2 = pl.ingest_pdf(str(pdf), store=FakeStore(), manifest=man,  # type: ignore[arg-type]
                       embedder=FakeEmbedder())  # type: ignore[arg-type]

    assert p1.paper_id == p2.paper_id
    assert calls["parse"] == 1  # second ingest skipped parsing
