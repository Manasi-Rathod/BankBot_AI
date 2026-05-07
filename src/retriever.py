import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

from src.embedder import embed_query


def retrieve_relevant_text(query, texts, embeddings, top_k=2):
    query_embedding = embed_query(query)

    similarities = cosine_similarity([query_embedding], embeddings)[0]
    top_indices = np.argsort(similarities)[-top_k:][::-1]

    retrieved = [texts[i] for i in top_indices]
    return "\n".join(retrieved)
