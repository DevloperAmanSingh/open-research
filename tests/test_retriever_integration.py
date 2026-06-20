import pytest


@pytest.mark.integration
def test_search_returns_chunks():
    from openresearch.agents.retriever import search

    hits = search("what is attention?", top_k=3)
    assert isinstance(hits, list)  # requires an ingested corpus in Qdrant
