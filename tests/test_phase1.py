"""Validation tests for Phase 1 vector-based persona routing."""

from src.personas import PERSONAS
from src.router import route_post_to_bots
from src.vector_store import get_vector_store


def test_vector_store_is_initialized_with_three_personas() -> None:
    """Vector store should return all three persona entries on search."""
    vector_store = get_vector_store()
    results = vector_store.similarity_search("artificial intelligence", k=10)

    assert len(PERSONAS) == 3
    assert len(results) == 3


def test_example_post_matches_bot_a() -> None:
    """Tech Maximalist (Bot A) should match strongly for the sample AI post."""
    test_post = "OpenAI just released a new model that might replace junior developers."
    matches = route_post_to_bots(test_post, threshold=0.85)
    matched_ids = {match["bot_id"] for match in matches}

    assert "A" in matched_ids


def test_threshold_09_and_07_behavior() -> None:
    """Lower threshold should return the same or more matches than higher threshold."""
    test_post = "OpenAI just released a new model that might replace junior developers."

    high_threshold_matches = route_post_to_bots(test_post, threshold=0.9)
    low_threshold_matches = route_post_to_bots(test_post, threshold=0.7)

    assert len(low_threshold_matches) >= len(high_threshold_matches)
    assert all("bot_id" in match and "similarity" in match for match in low_threshold_matches)


def test_unrelated_post_returns_empty_list() -> None:
    """A clearly unrelated post should not match personas above threshold."""
    unrelated_post = "Weather in Hisar today"
    matches = route_post_to_bots(unrelated_post, threshold=0.85)

    assert matches == []
