"""Phase 3 combat orchestration utilities.

This module composes the existing Phase 1 router and Phase 2 generation graph
without modifying prior phase code.
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from src.graph import generate_bot_post
from src.router import route_post_to_bots


class CombatEntry(BaseModel):
    """One generated response from a matched bot."""

    model_config = ConfigDict(extra="forbid")

    bot_id: str = Field(min_length=1, max_length=1)
    bot_name: str = Field(min_length=1, max_length=80)
    similarity: float = Field(ge=0.0, le=1.0)
    topic: str = Field(min_length=1, max_length=80)
    post_content: str = Field(min_length=1, max_length=280)


class CombatResult(BaseModel):
    """Structured output for a single combat run."""

    model_config = ConfigDict(extra="forbid")

    input_post: str = Field(min_length=1)
    threshold: float = Field(ge=0.0, le=1.0)
    results: list[CombatEntry]


def run_combat(post_content: str, threshold: float = 0.85) -> dict[str, Any]:
    """Route a post to relevant bots and generate one response per match.

    Args:
        post_content: Incoming social post to evaluate.
        threshold: Minimum semantic similarity for bot selection.

    Returns:
        A strict JSON-serializable dictionary containing the input post,
        threshold, and generated outputs for each matched bot.
    """
    matched_bots = route_post_to_bots(post_content=post_content, threshold=threshold)

    entries: list[CombatEntry] = []
    for match in matched_bots:
        generated = generate_bot_post(bot_id=str(match["bot_id"]))
        entries.append(
            CombatEntry(
                bot_id=str(match["bot_id"]),
                bot_name=str(match["bot_name"]),
                similarity=float(match["similarity"]),
                topic=str(generated["topic"]),
                post_content=str(generated["post_content"]),
            )
        )

    result = CombatResult(
        input_post=post_content,
        threshold=threshold,
        results=entries,
    )
    return result.model_dump()
