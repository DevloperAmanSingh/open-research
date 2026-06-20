import argparse
import asyncio

from openresearch.agents import retriever, synthesis
from openresearch.ingestion import pipeline


def main() -> None:
    ap = argparse.ArgumentParser(prog="openresearch")
    sub = ap.add_subparsers(dest="cmd", required=True)
    ing = sub.add_parser("ingest")
    ing.add_argument("path")
    ing.add_argument("--doi", default=None)
    ask = sub.add_parser("ask")
    ask.add_argument("query")
    ask.add_argument("--paper-id", default=None)
    args = ap.parse_args()

    if args.cmd == "ingest":
        paper = pipeline.ingest_pdf(args.path, doi=args.doi)
        print(f"ingested {paper.paper_id}: {paper.title}")
    elif args.cmd == "ask":
        chunks = retriever.search(args.query, paper_id=args.paper_id)
        answer, cites = asyncio.run(synthesis.synthesize(args.query, chunks))
        print(answer)
        for c in cites:
            print(f"  - [{c.chunk_id}] p{c.page}")


if __name__ == "__main__":
    main()
