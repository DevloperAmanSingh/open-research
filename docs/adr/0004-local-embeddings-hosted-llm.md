# ADR-0004: Local embeddings/rerank, hosted Claude LLM

**Status:** Accepted (2026-06-20)

**Context:** Portfolio must run locally, demo cheaply, and still produce high-quality
synthesis and Cypher.

**Decision:** Embeddings and reranking run **locally** (bge / bge-reranker via
sentence-transformers on MPS/CPU). The **LLM is hosted Claude** (Opus 4.8 for
synthesis/Cypher, Haiku 4.5 for router/critic).

**Consequences:** Near-zero demo cost, self-contained, adds a "serves ML models"
signal; only an LLM API key is required. Heavy ML deps are an optional extra so CI
stays offline.
