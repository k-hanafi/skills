def by_min_score(companies: list[dict], min_score: float) -> list[dict]:
	tmp = [c for c in companies if c["score"] is not None and c["score"] >= min_score]
	return sorted(tmp, key=lambda c: c["score"], reverse=True)
