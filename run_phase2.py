"""Simple runner for Phase 2 LangGraph autonomous content generation."""

import json

from src.graph import generate_bot_post


def main() -> None:
    """Generate and print one structured post for Bot A."""
    output = generate_bot_post("A")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
