# ADR-0001: Vertical-slice-then-deepen phasing

**Status:** Accepted (2026-06-20)

**Context:** Portfolio showcase; many subsystems (ingestion, graph, agents, eval, UI).

**Decision:** Build the thinnest end-to-end path first (1 paper → vector answer with
citations), then layer the graph, agents, hardening, and UI. Each phase after the
skeleton is independently demoable.

**Consequences:** Integration risk is paid down continuously; the impressive graph/
agent work lands after a working vector baseline it can be compared against.
Alternatives — subsystem-complete bottom-up (big-bang integration risk) and
graph-first (graph quality is hostage to LLM extraction) — were rejected.
