from openresearch.ids import content_hash_of, make_chunk_id, make_paper_id


def test_chunk_id_is_deterministic():
    a = make_chunk_id("paper1", "results/table-2", 3)
    b = make_chunk_id("paper1", "results/table-2", 3)
    assert a == b
    # UUID5 format: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx (36 chars)
    assert len(a) == 36
    assert "-" in a


def test_chunk_id_varies_with_inputs():
    base = make_chunk_id("paper1", "results", 0)
    assert base != make_chunk_id("paper1", "results", 1)
    assert base != make_chunk_id("paper2", "results", 0)
    assert base != make_chunk_id("paper1", "intro", 0)


def test_paper_id_prefers_doi():
    assert make_paper_id("10.1/abc", "deadbeef") == make_paper_id("10.1/ABC", "other")


def test_paper_id_falls_back_to_hash_when_no_doi():
    assert make_paper_id(None, "deadbeef") == make_paper_id(None, "deadbeef")
    assert make_paper_id(None, "deadbeef") != make_paper_id(None, "feedface")


def test_content_hash_stable():
    assert content_hash_of(b"abc") == content_hash_of(b"abc")
    assert len(content_hash_of(b"abc")) == 64
