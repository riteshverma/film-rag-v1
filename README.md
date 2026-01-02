I generated a csv file using generate_10k_films.py .
This main.py Actually Does

✔ Loads 10k+ film history
✔ Builds semantic embeddings
✔ Creates FAISS IVF + HNSW index
✔ Applies recency bias (time decay)
✔ Assigns ROI probability bands
✔ Makes a Buy / Negotiate / Reject call
✔ Produces LLM-ready context
