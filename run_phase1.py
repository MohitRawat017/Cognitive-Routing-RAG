"""Simple Phase 1 runner for vector-based bot routing."""

from src.router import route_post_to_bots


def main() -> None:
    """Run a demo routing pass for the assignment sample post."""
    test_post = "OpenAI just released a new model that might replace junior developers."
    matches = route_post_to_bots(test_post)

    print("Input post:")
    print(test_post)
    print("\nMatched bots:")

    if not matches:
        print("No bots matched above threshold.")
        return

    for match in matches:
        print(
            f"- {match['bot_id']} | {match['bot_name']} | "
            f"similarity={match['similarity']}"
        )


if __name__ == "__main__":
    main()
