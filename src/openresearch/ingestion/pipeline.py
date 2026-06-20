import pathlib

from openresearch.clients.qdrant import QdrantStore
from openresearch.ids import content_hash_of, make_paper_id
from openresearch.ingestion import qdrant_writer
from openresearch.ingestion.chunker import chunk_document
from openresearch.ingestion.manifest import PaperManifest
from openresearch.ingestion.parser import DoclingParser
from openresearch.providers.config import EmbedSettings
from openresearch.providers.local_models import LocalEmbedder
from openresearch.schemas import Paper


def ingest_pdf(
    pdf_path: str,
    *,
    doi: str | None = None,
    store: QdrantStore | None = None,
    manifest: PaperManifest | None = None,
    embedder: LocalEmbedder | None = None,
) -> Paper:
    store = store or QdrantStore()
    manifest = manifest or PaperManifest()
    embedder = embedder or LocalEmbedder()
    embed_version = EmbedSettings().model

    data = pathlib.Path(pdf_path).read_bytes()
    content_hash = content_hash_of(data)
    paper_id = make_paper_id(doi, content_hash)

    if manifest.is_ingested(paper_id, embed_version):
        return next(p for p in manifest.list_papers() if p.paper_id == paper_id)

    doc = DoclingParser().parse(pdf_path, doi=doi)
    paper = Paper(paper_id=paper_id, title=doc.title, content_hash=content_hash,
                  doi=doi, source_path=pdf_path)

    chunks = chunk_document(doc, paper_id)
    for c in chunks:
        c.embed_version = embed_version
    vectors = embedder.embed([c.text for c in chunks])

    qdrant_writer.ensure_collection(store, dense_dim=len(vectors[0]))
    qdrant_writer.upsert_chunks(store, chunks, vectors)
    manifest.record(paper, embed_version)
    return paper
