import pytest

from openresearch.clients.neo4j import Neo4jStore
from openresearch.clients.openalex import OpenAlexClient
from openresearch.clients.config import Neo4jSettings, OpenAlexSettings


def test_neo4j_healthcheck_true_on_ping(monkeypatch):
    store = Neo4jStore.__new__(Neo4jStore)

    class FakeSession:
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def run(self, q): return [{"ok": 1}]

    class FakeDriver:
        def session(self): return FakeSession()

    store._driver = FakeDriver()  # type: ignore[attr-defined]
    assert store.healthcheck() is True


@pytest.mark.asyncio
async def test_openalex_get_work_by_doi(monkeypatch):
    client = OpenAlexClient(OpenAlexSettings(mailto="x@y.z"))

    class FakeResp:
        status_code = 200
        def json(self): return {"id": "W123", "title": "T"}
        def raise_for_status(self): return None

    async def fake_get(url, **kw):
        return FakeResp()

    monkeypatch.setattr(client._client, "get", fake_get)
    work = await client.get_work_by_doi("10.1/abc")
    assert work["id"] == "W123"
