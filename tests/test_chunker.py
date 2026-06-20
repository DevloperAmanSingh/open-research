from openresearch.ingestion.chunker import chunk_document
from openresearch.ingestion.types import ParsedDoc, ParsedElement
from openresearch.schemas import BBox, ChunkKind


def _el(kind: ChunkKind, text: str, sp: str = "results", page: int = 1) -> ParsedElement:
    return ParsedElement(kind=kind, text=text, page=page, bbox=BBox(x0=0, y0=0, x1=1, y1=1),
                         section=sp.title(), section_path=sp)


def test_prose_groups_and_table_is_separate():
    doc = ParsedDoc(title="t", elements=[
        _el(ChunkKind.text, "a " * 10),
        _el(ChunkKind.text, "b " * 10),
        _el(ChunkKind.table, "| x | y |"),
    ])
    chunks = chunk_document(doc, "p1", max_words=100)
    assert any(c.kind is ChunkKind.table for c in chunks)
    assert len([c for c in chunks if c.kind is ChunkKind.text]) == 1


def test_chunk_ids_are_deterministic():
    doc = ParsedDoc(title="t", elements=[_el(ChunkKind.text, "hello world")])
    a = chunk_document(doc, "p1")
    b = chunk_document(doc, "p1")
    assert [c.chunk_id for c in a] == [c.chunk_id for c in b]


def test_word_budget_splits_across_elements():
    els = [_el(ChunkKind.text, "word " * 30) for _ in range(5)]
    doc = ParsedDoc(title="t", elements=els)
    chunks = chunk_document(doc, "p1", max_words=60)
    assert len([c for c in chunks if c.kind is ChunkKind.text]) >= 2
