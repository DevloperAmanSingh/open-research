# ADR-0002: Docling as the PDF parser

**Status:** Accepted (2026-06-20)

**Context:** Need tables, figures, equations, and per-element provenance for citation
highlighting. GROBID parses structure/references well but not table/figure content.
MinerU leads OmniDocBench on tables/formulas but is AGPL and GPU-leaning.

**Decision:** Use **Docling** (MIT) for sections/tables/figures/equations with
per-element bounding boxes. Bboxes power the UI "click citation → highlight" feature.
Runs on Apple MPS/CPU. GROBID kept only as a reference-parsing fallback (ADR-0003).

**Consequences:** Slightly behind MinerU on the hardest formulas; acceptable for the
demo corpus. Parser output is normalized to a `ParsedDoc` so MinerU could be swapped in.
