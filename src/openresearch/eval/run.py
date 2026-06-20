"""Live eval: ask each golden question against an ingested corpus and score faithfulness.
Run after ingesting the corpus: `uv run python -m openresearch.eval.run`."""
import asyncio
import json
import pathlib

from openresearch.agents import retriever, synthesis
from openresearch.eval.faithfulness import faithfulness

GOLDEN = pathlib.Path(__file__).parent / "golden_set" / "phase1.json"


async def main() -> None:
    items = json.loads(GOLDEN.read_text())
    scores = []
    for item in items:
        chunks = retriever.search(item["question"])
        answer, _ = await synthesis.synthesize(item["question"], chunks)
        score = await faithfulness(item["question"], answer, chunks)
        scores.append(score)
        print(f"[{score:.2f}] {item['question']}")
    print(f"\nmean faithfulness: {sum(scores) / len(scores):.3f}")


if __name__ == "__main__":
    asyncio.run(main())
