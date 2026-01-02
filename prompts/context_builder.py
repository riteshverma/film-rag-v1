def build_context(similar_films):
    context = "Relevant historical films from Bihar–Jharkhand region:\n\n"

    for f in similar_films:
        context += (
            f"- {f['name']} | {f['status']} | ROI {f['roi']}% | "
            f"{f['genre']} | {f['window']}\n"
        )

    context += (
        "\nBased on these patterns, analyze the new film conservatively "
        "from a distributor’s risk perspective."
    )

    return context
