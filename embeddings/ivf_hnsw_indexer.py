import faiss
import numpy as np

class IVF_HNSW_Indexer:
    def __init__(self, dim, nlist=100):
        quantizer = faiss.IndexHNSWFlat(dim, 32)
        self.index = faiss.IndexIVFFlat(
            quantizer,
            dim,
            nlist,
            faiss.METRIC_INNER_PRODUCT
        )

    def train(self, embeddings):
        self.index.train(np.array(embeddings))

    def add(self, embeddings):
        self.index.add(np.array(embeddings))

    def search(self, query_vec, k=10):
        return self.index.search(query_vec, k)

    def set_probe(self, nprobe=10):
        self.index.nprobe = nprobe
