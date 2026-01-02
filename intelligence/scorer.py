from intelligence.heuristics import RISKY_GENRES

def risk_adjusted_score(item):
    score = item["similarity_score"]

    if item["status"] == "Flop":
        score *= 0.85

    if item["roi"] > 50:
        score *= 1.15

    if item["genre"] in RISKY_GENRES:
        score *= 0.9

    return round(score, 4)
