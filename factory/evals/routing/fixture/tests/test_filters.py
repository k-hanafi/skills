from leads.filters import by_min_score


def test_keeps_scores_at_or_above_minimum():
	companies = [{"name": "a", "score": 9}, {"name": "b", "score": 3}, {"name": "c", "score": None}]
	assert [c["name"] for c in by_min_score(companies, 5)] == ["a"]
