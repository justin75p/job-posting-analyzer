from extractor import extract_skills


def test_basic_skills():
    result = extract_skills("We need Python and Flask experience")
    assert "Python" in result["required"]
    assert "Flask" in result["required"]