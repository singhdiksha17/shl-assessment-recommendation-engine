def recall_at_k(relevant_items, retrieved_items, k):
    retrieved_k = retrieved_items[:k]
    return len(set(relevant_items) & set(retrieved_k)) / len(relevant_items)


if __name__ == "__main__":
    # Example evaluation
    relevant = ["Numerical Reasoning Test"]
    retrieved = [
        "Numerical Reasoning Test",
        "Situational Judgment Test",
        "Verbal Reasoning Test"
    ]

    print("Recall@3:", recall_at_k(relevant, retrieved, 3))
