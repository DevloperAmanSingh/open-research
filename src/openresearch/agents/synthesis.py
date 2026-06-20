import re

from openresearch.providers.llm import LiteLLM
from openresearch.schemas import AnswerCitation, Chunk

SYSTEM = (
    "You answer questions about research papers using ONLY the provided context chunks. "
    "Every factual claim must cite its source chunk as [chunk_id]. "
    "If the context is insufficient, say so plainly. Do not use outside knowledge."
)


def build_messages(query: str, chunks: list[Chunk]) -> list[dict[str, str]]:
    ctx = "\n\n".join(f"[{c.chunk_id}] (p{c.page}, {c.section})\n{c.text}" for c in chunks)
    return [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": f"Context:\n{ctx}\n\nQuestion: {query}"},
    ]


def extract_citations(answer: str, chunks: list[Chunk]) -> list[AnswerCitation]:
    by_id = {c.chunk_id: c for c in chunks}
    out: list[AnswerCitation] = []
    seen: set[str] = set()
    for cid in re.findall(r"\[([0-9a-fA-F-]{8,})\]", answer):
        c = by_id.get(cid)
        if c and cid not in seen:
            seen.add(cid)
            out.append(AnswerCitation(paper_id=c.paper_id, chunk_id=c.chunk_id,
                                      page=c.page, bbox=c.bbox))
    return out


async def synthesize(
    query: str, chunks: list[Chunk], llm: LiteLLM | None = None
) -> tuple[str, list[AnswerCitation]]:
    llm = llm or LiteLLM()
    answer = await llm.acomplete("synthesis", build_messages(query, chunks))
    return answer, extract_citations(answer, chunks)
