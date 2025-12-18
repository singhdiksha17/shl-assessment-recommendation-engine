# SHL Assessment Recommendation Engine

## Overview
This project implements a semantic Assessment Recommendation Engine for SHL.  
Given a user's requirements in natural language (e.g., role, skill, job level), the system recommends the most relevant SHL assessments.

The solution uses modern NLP techniques, vector similarity search, and a REST API for easy interaction.

---

## Problem Statement
Organizations need a way to identify the most relevant assessments from a large catalogue based on hiring requirements.  
This project solves that problem by mapping user queries and assessments into a shared semantic space and retrieving the closest matches.

---

## Solution Architecture
1. **Dataset**
   - A representative SHL assessment catalogue is stored in CSV format.
   - Textual fields such as assessment name, description, test type, and job level are combined.

2. **Embeddings**
   - SentenceTransformers are used to convert assessments and user queries into dense vector embeddings.

3. **Similarity Search**
   - FAISS is used to perform efficient nearest-neighbor search over assessment embeddings.

4. **API Layer**
   - FastAPI exposes the recommendation engine through a REST endpoint.
   - Swagger UI allows easy testing through the browser.

5. **Evaluation**
   - Recall@K is used to measure whether relevant assessments appear in the top-K recommendations.

---

## Technology Stack
- Python 3.11
- Pandas
- SentenceTransformers
- FAISS
- FastAPI
- Uvicorn

```

## Project Structure
shl-assessment-recommender/
├── api/ # FastAPI application
├── recommender/ # Recommendation logic
├── embeddings/ # Embedding & FAISS index creation
├── evaluation/ # Evaluation scripts
├── data/
│ ├── raw/ # Raw assessment data
│ └── processed/ # Processed embeddings
├── requirements.txt
└── README.md


```

## Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv venv

2. Activate Virtual Environment

Windows

venv\Scripts\activate

3. Install Dependencies
pip install -r requirements.txt

Build Embeddings and Index
python embeddings/build_index.py


This step generates vector embeddings and stores the FAISS index.

Run the API Server
uvicorn api.main:app --reload


Open the browser at:

http://127.0.0.1:8000/docs

API Usage
Endpoint
GET /recommend

Parameters

query (string): User requirements (e.g., "numerical reasoning test for managers")

k (integer): Number of recommendations

Example Response
[
  {
    "assessment_name": "Numerical Reasoning Test",
    "description": "Measures numerical problem solving ability",
    "test_type": "Cognitive",
    "duration": 30,
    "job_level": "Mid"
  }
]

Evaluation

Evaluation is performed using Recall@K.

Run:

python evaluation/evaluate.py


Example Output:

Recall@3: 1.0


This confirms that relevant assessments are successfully retrieved in the top-K results.

Assumptions & Limitations

The dataset is representative and not exhaustive.

Recommendation quality improves with larger and more diverse data.

Currently, recommendations are based purely on semantic similarity.

Future Enhancements

Add filtering by duration and job level

Use cross-encoder re-ranking

Add LLM-based explanations for recommendations

Integrate a real SHL catalogue when available

Author
Diksha Singh