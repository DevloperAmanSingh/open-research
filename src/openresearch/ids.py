import hashlib


def content_hash_of(data: bytes) -> str:
    """SHA-256 of raw file bytes; used for idempotent dedup."""
    return hashlib.sha256(data).hexdigest()


def make_paper_id(doi: str | None, content_hash: str) -> str:
    """Deterministic paper id. Prefers normalized DOI; falls back to content hash."""
    key = f"doi:{doi.strip().lower()}" if doi else f"hash:{content_hash}"
    return hashlib.sha1(key.encode()).hexdigest()[:16]


def make_chunk_id(paper_id: str, section_path: str, ordinal: int) -> str:
    """Deterministic chunk id — same value in Qdrant (point id) and Neo4j (Chunk.chunk_id)."""
    key = f"{paper_id}:{section_path}:{ordinal}"
    return hashlib.sha1(key.encode()).hexdigest()[:16]
