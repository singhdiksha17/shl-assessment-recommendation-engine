from fastapi import FastAPI
from recommender.recommender import recommend

app = FastAPI(
    title="SHL Assessment Recommendation Engine",
    description="Recommends SHL assessments based on user requirements",
    version="1.0"
)

@app.get("/recommend")
def recommend_assessments(query: str, k: int = 3):
    results = recommend(query, k)
    return results.drop(columns=["combined_text"]).to_dict(orient="records")

