# ADR-0005: LiteLLM as the unified LLM client

**Status:** Accepted (2026-06-20)

**Context:** Want provider-agnostic LLM calls, retries/fallbacks, cost tracking, and
clean tracing without scattering model strings through the code.

**Decision:** All LLM calls go through **LiteLLM** behind the `LLM` provider interface.
Models are addressed by role alias (synthesis/router/extractor/critic/cypher) resolved
from config. LiteLLM's Langfuse callback auto-logs traces + cost; its caching layer
serves the Phase 4 query cache. Phase 4 may promote to the LiteLLM proxy for
centralized rate-limits/budgets.

**Consequences:** One integration point for all LLM concerns; swapping providers is a
config change.
