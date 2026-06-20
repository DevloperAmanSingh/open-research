import hashlib
import uuid

_CHUNK_NS = uuid.UUID("6ba7b810-9dad-11d1-80b4-00c04fd430c8")  # DNS namespace


def content_hash_of(data: bytes) -> str:
    """SHA-256 of raw file bytes; used for idempotent dedup."""
    return hashlib.sha256(data).hexdigest()


def make_paper_id(doi: str | None, content_hash: str) -> str:
    """Deterministic paper id. Prefers normalized DOI; falls back to content hash."""
    key = f"doi:{doi.strip().lower()}" if doi else f"hash:{content_hash}"
    return hashlib.sha1(key.encode()).hexdigest()[:16]


def make_chunk_id(paper_id: str, section_path: str, ordinal: int) -> str:
    """Deterministic chunk id as UUID5 — valid as Qdrant point id and Neo4j Chunk.chunk_id."""
    key = f"{paper_id}:{section_path}:{ordinal}"
    return str(uuid.uuid5(_CHUNK_NS, key))
