import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import os

# Load dataset
df = pd.read_csv("data/raw/shl_catalogue.csv")

# Combine text fields
df["combined_text"] = (
    df["assessment_name"] + " " +
    df["description"] + " " +
    df["test_type"] + " " +
    df["job_level"]
)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create embeddings
embeddings = model.encode(
    df["combined_text"].tolist(),
    show_progress_bar=True
)

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

# Save outputs
os.makedirs("data/processed", exist_ok=True)
faiss.write_index(index, "data/processed/faiss.index")
df.to_pickle("data/processed/assessments.pkl")

print("✅ Embeddings and FAISS index created successfully")
