import pytest

from openresearch.eval.faithfulness import faithfulness, parse_score
from openresearch.schemas import BBox, Chunk, ChunkKind


def test_parse_score():
    assert parse_score("0.8 — mostly supported") == 0.8
    assert parse_score("no number here") == 0.0


@pytest.mark.asyncio
async def test_faithfulness_uses_judge():
    class FakeLLM:
        async def acomplete(self, role: str, messages: list, **kw: object) -> str:
            return "0.9"

    c = Chunk(chunk_id="1", paper_id="p", section="s", section_path="s", page=1,
              bbox=BBox(x0=0, y0=0, x1=1, y1=1), text="x", kind=ChunkKind.text)
    assert await faithfulness("q", "a", [c], llm=FakeLLM()) == 0.9  # type: ignore[arg-type]
