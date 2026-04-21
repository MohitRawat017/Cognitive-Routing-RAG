"""Validation tests for Phase 2 autonomous content engine."""

from src.graph import generate_bot_post
from src.tools import mock_searxng_search


def test_mock_search_returns_headline_text() -> None:
    """Mock search should return a non-empty string of headlines."""
    result = mock_searxng_search.invoke({"query": "ai market"})

    assert isinstance(result, str)
    assert len(result.strip()) > 0
    assert "OpenAI" in result or "equities" in result


def test_generate_bot_post_for_a_has_required_shape() -> None:
    """Generated post for Bot A must follow strict output keys and limits."""
    output = generate_bot_post("A")

    assert set(output.keys()) == {"bot_id", "topic", "post_content"}
    assert output["bot_id"] == "A"
    assert len(output["post_content"]) <= 280


def test_generate_bot_post_for_b_has_required_shape() -> None:
    """Generated post for Bot B must follow strict output keys and limits."""
    output = generate_bot_post("B")

    assert set(output.keys()) == {"bot_id", "topic", "post_content"}
    assert output["bot_id"] == "B"
    assert len(output["post_content"]) <= 280


def test_generate_bot_post_for_c_has_required_shape() -> None:
    """Generated post for Bot C must follow strict output keys and limits."""
    output = generate_bot_post("C")

    assert set(output.keys()) == {"bot_id", "topic", "post_content"}
    assert output["bot_id"] == "C"
    assert len(output["post_content"]) <= 280
