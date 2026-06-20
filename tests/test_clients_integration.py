import pytest


@pytest.mark.integration
def test_qdrant_and_neo4j_healthcheck():
    from openresearch.clients import Neo4jStore, QdrantStore

    assert QdrantStore().healthcheck() is True
    assert Neo4jStore().healthcheck() is True
