from assignment_02_types import summarize_scores


def test_summarize_scores_returns_named_statistics():
    result = summarize_scores([80, 90, 100])
    assert result == {"count": 3, "average": 90.0, "highest": 100}


def test_summarize_scores_works_with_decimal_scores():
    result = summarize_scores([81.5, 92.5])
    assert result["count"] == 2
    assert result["average"] == 87.0
    assert result["highest"] == 92.5
