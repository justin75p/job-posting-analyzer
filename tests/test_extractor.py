from extractor import extract_skills


def test_basic_skills():
    result = extract_skills("We need Python and Flask experience")
    assert "Python" in result["required"]
    assert "Flask" in result["required"]

def test_java_not_in_javascript():
    result = extract_skills("JavaScript developer wanted")
    assert "Java" not in result["required"]
    assert "JavaScript" in result["required"]


def test_no_skills():
    result = extract_skills("Great communication and teamwork")
    assert result["required"] == []