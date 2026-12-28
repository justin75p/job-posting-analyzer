from matcher import calculate_match


def test_basic_match():
    result = calculate_match(["Python", "SQL", "Docker"], ["Python", "Git"])
    assert result["score"] == 33
    assert result["matching"] == ["Python"]
    assert result["missing"] == ["SQL", "Docker"]


def test_perfect_match():
    result = calculate_match(["Python", "SQL"], ["Python", "SQL", "Git"])
    assert result["score"] == 100
    assert result["missing"] == []


def test_empty_posting():
    result = calculate_match([], ["Python"])
    assert result["score"] == 0