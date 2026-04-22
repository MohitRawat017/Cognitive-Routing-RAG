"""Validation tests for Phase 3 combat orchestration."""

from __future__ import annotations

from src.combat import run_combat


def test_run_combat_returns_required_root_shape() -> None:
    """Combat output should include required root keys and value types."""
    test_post = "OpenAI just released a new model that might replace junior developers."
    output = run_combat(post_content=test_post, threshold=0.85)

    assert set(output.keys()) == {"input_post", "threshold", "results"}
    assert output["input_post"] == test_post
    assert isinstance(output["results"], list)


def test_run_combat_result_entries_have_required_fields() -> None:
    """Each generated combat entry should follow strict output shape and limits."""
    test_post = "OpenAI just released a new model that might replace junior developers."
    output = run_combat(post_content=test_post, threshold=0.85)

    assert any(entry["bot_id"] == "A" for entry in output["results"])

    for entry in output["results"]:
        assert set(entry.keys()) == {
            "bot_id",
            "bot_name",
            "similarity",
            "topic",
            "post_content",
        }
        assert entry["bot_id"] in {"A", "B", "C"}
        assert 0.0 <= entry["similarity"] <= 1.0
        assert len(entry["post_content"]) <= 280


def test_run_combat_unrelated_post_returns_empty_results() -> None:
    """An unrelated post should produce no matched combat entries."""
    output = run_combat(post_content="Weather in Hisar today", threshold=0.85)

    assert output["results"] == []


def test_run_combat_threshold_monotonicity() -> None:
    """Lower threshold should produce same or more results than high threshold."""
    test_post = "OpenAI just released a new model that might replace junior developers."

    high_threshold_output = run_combat(post_content=test_post, threshold=0.9)
    low_threshold_output = run_combat(post_content=test_post, threshold=0.7)

    assert len(low_threshold_output["results"]) >= len(high_threshold_output["results"])
