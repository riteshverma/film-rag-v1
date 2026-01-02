class Retriever:
    def __init__(self, index, embedder, metadata):
        self.index = index
        self.embedder = embedder
        self.metadata = metadata

    def search(self, query, top_k):
        query_vec = self.embedder.encode([query])
        scores, indices = self.index.search(query_vec, top_k)

        results = []
        for idx, score in zip(indices[0], scores[0]):
            record = self.metadata[idx].copy()
            record["similarity_score"] = float(score)
            results.append(record)

        return results
