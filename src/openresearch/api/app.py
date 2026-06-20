import pathlib
import tempfile

from fastapi import FastAPI, UploadFile

from openresearch.agents import retriever, synthesis
from openresearch.ingestion import pipeline
from openresearch.ingestion.manifest import PaperManifest
from openresearch.schemas import QueryRequest, QueryResponse, Route, RouteDecision

app = FastAPI(title="openresearch")


@app.post("/ingest")
async def ingest(file: UploadFile) -> dict[str, str]:
    suffix = pathlib.Path(file.filename or "x.pdf").suffix
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(await file.read())
        path = tmp.name
    paper = pipeline.ingest_pdf(path)
    return {"paper_id": paper.paper_id, "title": paper.title}


@app.get("/papers")
def papers() -> list[dict[str, object]]:
    return [p.model_dump() for p in PaperManifest().list_papers()]


@app.post("/query", response_model=QueryResponse)
async def query(req: QueryRequest) -> QueryResponse:
    chunks = retriever.search(req.query, paper_id=req.paper_id)
    answer, citations = await synthesis.synthesize(req.query, chunks)
    return QueryResponse(answer=answer, citations=citations,
                         route=RouteDecision(route=Route.local), confidence=1.0)
