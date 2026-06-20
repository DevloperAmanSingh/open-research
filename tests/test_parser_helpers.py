from openresearch.ingestion.parser import section_path


def test_section_path_slugifies_trail():
    assert section_path(["Results", "BLEU Scores"]) == "results/bleu-scores"


def test_section_path_defaults_to_body():
    assert section_path([]) == "body"
