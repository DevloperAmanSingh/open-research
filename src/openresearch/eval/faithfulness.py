import re

from openresearch.providers.llm import LiteLLM
from openresearch.schemas import Chunk

JUDGE = (
    "You are a strict grader. Given a question, a candidate answer, and the source "
    "context, output ONLY a number between 0.0 and 1.0 indicating how fully the answer "
    "is supported by the context (1.0 = every claim supported, 0.0 = unsupported)."
)


def build_judge_messages(question: str, answer: str, chunks: list[Chunk]) -> list[dict[str, str]]:
    ctx = "\n\n".join(c.text for c in chunks)
    return [
        {"role": "system", "content": JUDGE},
        {"role": "user", "content": f"Question: {question}\nAnswer: {answer}\nContext:\n{ctx}"},
    ]


def parse_score(text: str) -> float:
    m = re.search(r"[01](?:\.\d+)?", text)
    return float(m.group()) if m else 0.0


async def faithfulness(
    question: str, answer: str, chunks: list[Chunk], llm: LiteLLM | None = None
) -> float:
    llm = llm or LiteLLM()
    out = await llm.acomplete("critic", build_judge_messages(question, answer, chunks))
    return parse_score(out)
