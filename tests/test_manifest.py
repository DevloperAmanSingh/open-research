from openresearch.ingestion.manifest import PaperManifest
from openresearch.schemas import Paper


def test_manifest_records_and_dedups(tmp_path):
    man = PaperManifest(str(tmp_path / "m.db"))
    p = Paper(paper_id="p1", title="t", content_hash="h")
    assert man.is_ingested("p1", "bge") is False
    man.record(p, "bge")
    assert man.is_ingested("p1", "bge") is True
    assert man.is_ingested("p1", "other-version") is False
    assert [x.paper_id for x in man.list_papers()] == ["p1"]
