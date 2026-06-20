from openresearch.ids import make_chunk_id
from openresearch.ingestion.types import ParsedDoc
from openresearch.schemas import BBox, Chunk, ChunkKind


def _words(parts: list[str]) -> int:
    return sum(len(p.split()) for p in parts)


def chunk_document(doc: ParsedDoc, paper_id: str, max_words: int = 220) -> list[Chunk]:
    """Group consecutive prose within the same section+page up to a word budget;
    emit tables/figures/equations as standalone chunks."""
    chunks: list[Chunk] = []
    ordinal: dict[str, int] = {}
    buf: list[str] = []
    meta: tuple[str, str, int, BBox] | None = None

    def next_ordinal(sp: str) -> int:
        n = ordinal.get(sp, 0)
        ordinal[sp] = n + 1
        return n

    def flush() -> None:
        nonlocal buf, meta
        if buf and meta is not None:
            section, sp, page, bbox = meta
            n = next_ordinal(sp)
            chunks.append(Chunk(
                chunk_id=make_chunk_id(paper_id, sp, n), paper_id=paper_id,
                section=section, section_path=sp, page=page, bbox=bbox,
                text=" ".join(buf), kind=ChunkKind.text,
            ))
        buf, meta = [], None

    for el in doc.elements:
        if el.kind is ChunkKind.text:
            same_block = meta is not None and meta[1] == el.section_path and meta[2] == el.page
            if meta is not None and not same_block:
                flush()
            if meta is None:
                meta = (el.section, el.section_path, el.page, el.bbox)
            buf.append(el.text)
            if _words(buf) >= max_words:
                flush()
        else:
            flush()
            n = next_ordinal(el.section_path)
            chunks.append(Chunk(
                chunk_id=make_chunk_id(paper_id, el.section_path, n), paper_id=paper_id,
                section=el.section, section_path=el.section_path, page=el.page,
                bbox=el.bbox, text=el.text, kind=el.kind,
            ))
    flush()
    return chunks
