from enum import Enum

from pydantic import BaseModel, Field


class ChunkKind(str, Enum):
    text = "text"
    table = "table"
    figure_caption = "figure_caption"
    equation = "equation"


class ConceptKind(str, Enum):
    method = "Method"
    dataset = "Dataset"
    metric = "Metric"
    model = "Model"


class Route(str, Enum):
    local = "local"
    graph = "graph"
    hybrid = "hybrid"


class BBox(BaseModel):
    x0: float
    y0: float
    x1: float
    y1: float


class Author(BaseModel):
    author_id: str
    name: str
    openalex_id: str | None = None


class Venue(BaseModel):
    venue_id: str
    name: str


class Concept(BaseModel):
    concept_id: str
    name: str
    kind: ConceptKind
    aliases: list[str] = Field(default_factory=list)


class Paper(BaseModel):
    paper_id: str
    title: str
    content_hash: str
    doi: str | None = None
    openalex_id: str | None = None
    year: int | None = None
    abstract: str | None = None
    authors: list[Author] = Field(default_factory=list)
    venue: Venue | None = None
    source_path: str | None = None


class Chunk(BaseModel):
    chunk_id: str
    paper_id: str
    section: str
    section_path: str
    page: int
    bbox: BBox
    text: str
    kind: ChunkKind = ChunkKind.text
    embed_version: str | None = None


class Citation(BaseModel):
    src_paper_id: str
    dst_paper_id: str | None = None
    dst_doi: str | None = None
    resolved: bool = False


class QueryRequest(BaseModel):
    query: str
    paper_id: str | None = None
    stream: bool = False


class AnswerCitation(BaseModel):
    paper_id: str
    chunk_id: str
    page: int
    bbox: BBox | None = None


class RouteDecision(BaseModel):
    route: Route
    sub_queries: list[str] = Field(default_factory=list)


class QueryResponse(BaseModel):
    answer: str
    citations: list[AnswerCitation]
    route: RouteDecision
    confidence: float = 1.0
    trace_id: str | None = None
