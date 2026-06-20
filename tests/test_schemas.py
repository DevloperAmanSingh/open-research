import pytest
from pydantic import ValidationError

from openresearch.schemas import (
    BBox,
    Chunk,
    ChunkKind,
    Concept,
    ConceptKind,
    Paper,
    QueryRequest,
    QueryResponse,
    Route,
    RouteDecision,
)


def test_paper_roundtrips():
    p = Paper(paper_id="p1", title="Attention Is All You Need", content_hash="x")
    assert Paper.model_validate(p.model_dump()) == p


def test_chunk_requires_bbox_and_page():
    c = Chunk(
        chunk_id="c1", paper_id="p1", section="Results", section_path="results",
        page=7, bbox=BBox(x0=0, y0=0, x1=1, y1=1), text="...", kind=ChunkKind.table,
    )
    assert c.kind is ChunkKind.table
    assert c.page == 7


def test_concept_kind_is_constrained():
    Concept(concept_id="k1", name="SQuAD", kind=ConceptKind.dataset)
    with pytest.raises(ValidationError):
        Concept(concept_id="k2", name="bad", kind="not-a-kind")  # type: ignore[arg-type]


def test_query_request_defaults():
    q = QueryRequest(query="what is attention?")
    assert q.paper_id is None
    assert q.stream is False


def test_query_response_shape():
    r = QueryResponse(
        answer="x",
        citations=[],
        route=RouteDecision(route=Route.local, sub_queries=[]),
        confidence=0.9,
        trace_id=None,
    )
    assert r.route.route is Route.local
