# ADR-0003: Citations from OpenAlex, not PDF bibliography parsing

**Status:** Accepted (2026-06-20)

**Context:** CITES edges need accurate references. Parsing/fuzzy-matching bibliography
strings from PDFs is error-prone.

**Decision:** Resolve each paper to OpenAlex by DOI/title and pull `referenced_works`
directly from the API to build CITES edges. GROBID bibliography parsing is a fallback
only for papers not indexed in OpenAlex.

**Consequences:** More accurate edges, fewer parsing bugs, one fewer hard dependency
on GROBID. Adds an OpenAlex API dependency (cached, polite pool).
