import pathlib

import pytest


@pytest.mark.integration
def test_parse_real_pdf():
    from openresearch.ingestion.parser import DoclingParser

    pdf = pathlib.Path("tests/data/sample.pdf")
    assert pdf.exists(), "drop a small sample PDF at tests/data/sample.pdf to run this"
    doc = DoclingParser().parse(str(pdf))
    assert doc.title
    assert len(doc.elements) > 0
