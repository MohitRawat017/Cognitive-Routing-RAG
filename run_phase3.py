"""Simple runner for Phase 3 combat orchestration."""

from __future__ import annotations

import json

from src.combat import run_combat


def main() -> None:
    """Run one combat simulation for the assignment sample post."""
    sample_post = "OpenAI just released a new model that might replace junior developers."
    output = run_combat(post_content=sample_post, threshold=0.85)
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
