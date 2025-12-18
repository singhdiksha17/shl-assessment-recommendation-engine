import faiss
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer

# Load processed data
df = pd.read_pickle("data/processed/assessments.pkl")
index = faiss.read_index("data/processed/faiss.index")
model = SentenceTransformer("all-MiniLM-L6-v2")

def recommend(query, k=3):
    """
    Given a user query, return top-k matching assessments
    """
    query_embedding = model.encode([query])
    distances, indices = index.search(np.array(query_embedding), k)
    return df.iloc[indices[0]]
