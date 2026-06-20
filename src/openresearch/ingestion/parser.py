import re

from openresearch.ingestion.types import ParsedDoc, ParsedElement
from openresearch.schemas import BBox, ChunkKind


def section_path(headings: list[str]) -> str:
    """Slugify a heading trail into a stable path, e.g. ['Results','BLEU'] -> 'results/bleu'."""
    parts = []
    for h in headings:
        slug = re.sub(r"[^a-z0-9]+", "-", h.strip().lower()).strip("-")
        if slug:
            parts.append(slug)
    return "/".join(parts) if parts else "body"


class DoclingParser:
    """PDF -> ParsedDoc via Docling. The heavy import is lazy (extra: parsing).

    Note: Docling's item attribute names (`label`, `prov`, `bbox.l/t/r/b`) can shift
    across versions — adjust the mapping below to the installed docling at integration time.
    """

    def parse(self, pdf_path: str, *, doi: str | None = None) -> ParsedDoc:
        from docling.document_converter import DocumentConverter

        dl = DocumentConverter().convert(pdf_path).document
        title = getattr(dl, "name", None) or "untitled"
        elements: list[ParsedElement] = []
        headings: list[str] = []

        for item, _level in dl.iterate_items():
            label = getattr(item, "label", "")
            prov = getattr(item, "prov", None)
            if not prov:
                continue
            page = prov[0].page_no
            b = prov[0].bbox
            bbox = BBox(x0=b.l, y0=b.t, x1=b.r, y1=b.b)

            if label in ("section_header", "title"):
                headings = [getattr(item, "text", "")]
                continue
            if label == "table":
                text, kind = item.export_to_markdown(), ChunkKind.table
            elif label in ("picture", "figure"):
                cap = getattr(item, "caption_text", None)
                text = cap(dl) if callable(cap) else (cap or "")
                kind = ChunkKind.figure_caption
            elif label == "formula":
                text, kind = getattr(item, "text", ""), ChunkKind.equation
            else:
                text, kind = getattr(item, "text", ""), ChunkKind.text

            if not text.strip():
                continue
            elements.append(ParsedElement(
                kind=kind, text=text, page=page, bbox=bbox,
                section=headings[-1] if headings else "Body",
                section_path=section_path(headings),
            ))
        return ParsedDoc(title=title, doi=doi, elements=elements)
