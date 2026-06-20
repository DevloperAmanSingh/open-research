import pytest

from openresearch.agents.synthesis import build_messages, extract_citations, synthesize
from openresearch.schemas import BBox, Chunk, ChunkKind

CID = "123e4567-e89b-12d3-a456-426614174000"


def _chunk() -> Chunk:
    return Chunk(chunk_id=CID, paper_id="p1", section="Results", section_path="results",
                 page=4, bbox=BBox(x0=0, y0=0, x1=1, y1=1), text="BLEU 28.4", kind=ChunkKind.text)


def test_extract_citations_maps_ids():
    cites = extract_citations(f"The score is 28.4 [{CID}].", [_chunk()])
    assert len(cites) == 1 and cites[0].page == 4


def test_build_messages_includes_context():
    msgs = build_messages("q?", [_chunk()])
    assert "BLEU 28.4" in msgs[1]["content"]


@pytest.mark.asyncio
async def test_synthesize_uses_llm():
    class FakeLLM:
        async def acomplete(self, role: str, messages: list, **kw: object) -> str:
            return f"Answer [{CID}]."

    ans, cites = await synthesize("q", [_chunk()], llm=FakeLLM())  # type: ignore[arg-type]
    assert "Answer" in ans and len(cites) == 1
