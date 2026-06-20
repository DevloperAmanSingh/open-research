import pytest


@pytest.mark.integration
def test_local_embedder_returns_vectors():
    from openresearch.providers.local_models import LocalEmbedder

    emb = LocalEmbedder()
    vecs = emb.embed(["hello world", "attention is all you need"])
    assert len(vecs) == 2
    assert len(vecs[0]) == 768  # bge-base dim
