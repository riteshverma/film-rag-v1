import pandas as pd
import json
import numpy as np

from config import (
    DATA_PATH,
    EMBEDDING_MODEL,
    TOP_K
)

from embeddings.embedder import Embedder
from embeddings.ivf_hnsw_indexer import IVF_HNSW_Indexer
from embeddings.retriever import Retriever

from intelligence.time_decay import time_decay_score
from intelligence.roi_bands import roi_band
from intelligence.scorer import risk_adjusted_score
from intelligence.decision_engine import decision

from prompts.context_builder import build_context


# --------------------------------------------------
# 1. Load Data
# --------------------------------------------------
df = pd.read_csv(DATA_PATH)

def film_to_chunk(row):
    return (
        f"Film {row['name']} released in {row['year']} "
        f"in Bihar-Jharkhand region was a {row['status']}. "
        f"Genre was {row['genre']} with {row['star_power']} star power. "
        f"It released during {row['window']} window on {row['screens']} screens. "
        f"Budget was {row['budget']} crore and regional gross was {row['gross']} crore. "
        f"Distributor ROI was {row['roi']} percent. "
        f"Ground insight: {row['notes']}."
    )

chunks = df.apply(film_to_chunk, axis=1).tolist()
metadata = df.to_dict(orient="records")


# --------------------------------------------------
# 2. Embeddings
# --------------------------------------------------
embedder = Embedder(EMBEDDING_MODEL)
embeddings = embedder.encode(chunks)


# --------------------------------------------------
# 3. FAISS IVF + HNSW Index
# --------------------------------------------------
dimension = embeddings.shape[1]

indexer = IVF_HNSW_Indexer(
    dim=dimension,
    nlist=int(np.sqrt(len(embeddings)))  # rule of thumb
)

indexer.train(embeddings)
indexer.add(embeddings)
indexer.set_probe(nprobe=10)


# --------------------------------------------------
# 4. Retriever
# --------------------------------------------------
retriever = Retriever(
    index=indexer.index,
    embedder=embedder,
    metadata=metadata
)


# --------------------------------------------------
# 5. Query (Sample 16th Film)
# --------------------------------------------------
query = (
    "Medium star power action film releasing in non-festive window "
    "on around 120 screens in Bihar Jharkhand"
)

retrieved = retriever.search(query, TOP_K)


# --------------------------------------------------
# 6. Intelligence Layers
# --------------------------------------------------
for film in retrieved:
    film["final_score"] = time_decay_score(
        similarity=film["similarity_score"],
        release_year=film["year"]
    )
    film["roi_band"] = roi_band(film["roi"])


# --------------------------------------------------
# 7. Decision
# --------------------------------------------------
decision_tag = decision(retrieved)


# --------------------------------------------------
# 8. Context for Ollama / LLM
# --------------------------------------------------
context = build_context(retrieved)
context += f"\n\nFINAL RECOMMENDATION: {decision_tag}\n"


# --------------------------------------------------
# 9. Output
# --------------------------------------------------
print("===================================================")
print(context)
print("===================================================")
