def decision(retrieved_films):
    avg_score = sum(f["final_score"] for f in retrieved_films) / len(retrieved_films)
    hit_ratio = sum(1 for f in retrieved_films if f["status"] == "Hit") / len(retrieved_films)

    if avg_score > 0.75 and hit_ratio >= 0.6:
        return "BUY"

    if avg_score > 0.55 and hit_ratio >= 0.4:
        return "NEGOTIATE"

    return "REJECT"
