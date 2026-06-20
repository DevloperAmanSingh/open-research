from pydantic import BaseModel, Field

from openresearch.schemas import BBox, ChunkKind


class ParsedElement(BaseModel):
    kind: ChunkKind
    text: str
    page: int
    bbox: BBox
    section: str
    section_path: str


class ParsedDoc(BaseModel):
    title: str
    doi: str | None = None
    abstract: str | None = None
    elements: list[ParsedElement] = Field(default_factory=list)
