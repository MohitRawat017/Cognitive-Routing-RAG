"""Routing logic for selecting bots by semantic similarity."""

from math import sqrt

from src.personas import PERSONAS
from src.vector_store import get_embeddings, get_vector_store


def _cosine_similarity(vector_a: list[float], vector_b: list[float]) -> float:
    """Compute cosine similarity between two embedding vectors."""
    dot_product = sum(a * b for a, b in zip(vector_a, vector_b, strict=False))
    norm_a = sqrt(sum(a * a for a in vector_a))
    norm_b = sqrt(sum(b * b for b in vector_b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot_product / (norm_a * norm_b)


def route_post_to_bots(post_content: str, threshold: float = 0.85) -> list[dict]:
    """
    Route a post to relevant bots using semantic similarity.

    Args:
        post_content: Incoming post text to evaluate.
        threshold: Minimum similarity required to include a bot.

    Returns:
        Matching bots as dictionaries with bot_id, bot_name, and similarity score.
    """
    if not post_content.strip():
        return []

    vector_store = get_vector_store()
    embeddings = get_embeddings()
    results = vector_store.similarity_search_with_score(post_content, k=len(PERSONAS))
    query_embedding = embeddings.embed_query(post_content)

    matched_bots: list[dict] = []
    for document, _distance in results:
        persona_text = str(document.metadata.get("persona", document.page_content))
        persona_embedding = embeddings.embed_query(persona_text)
        similarity = _cosine_similarity(query_embedding, persona_embedding)
        if similarity > threshold:
            matched_bots.append(
                {
                    "bot_id": document.metadata["bot_id"],
                    "bot_name": document.metadata["bot_name"],
                    "similarity": round(similarity, 4),
                }
            )

    return matched_bots
