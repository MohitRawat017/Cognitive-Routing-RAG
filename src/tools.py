"""Phase 2 mock tools used by the autonomous content engine."""

from langchain.tools import tool


@tool
def mock_searxng_search(query: str) -> str:
    """Returns hardcoded recent news headlines based on keywords."""
    normalized_query = query.lower()

    keyword_headlines: dict[str, list[str]] = {
        "ai": [
            "OpenAI announces enterprise safety controls for frontier models.",
            "Anthropic publishes benchmark gains on long-context reasoning.",
            "EU regulators propose new transparency labels for generative AI.",
        ],
        "crypto": [
            "Bitcoin options volume spikes ahead of macro policy decision.",
            "Major exchange rolls out proof-of-reserves dashboard update.",
            "Stablecoin issuer expands real-time attestation reporting.",
        ],
        "market": [
            "US equities close mixed as mega-cap tech leads late rally.",
            "Bond yields slip after softer inflation expectations print.",
            "Analysts rotate toward quality growth as earnings season starts.",
        ],
        "ev": [
            "Global EV deliveries rise as battery costs continue to decline.",
            "Automaker unveils next-gen fast-charging platform for 2027.",
            "Charging-network operators announce cross-provider roaming deal.",
        ],
        "energy": [
            "Oil trades in tight range as supply guidance offsets demand fears.",
            "Grid operators invest in storage to stabilize peak summer loads.",
            "Solar financing costs ease as rates stabilize across key regions.",
        ],
        "policy": [
            "Lawmakers debate AI liability framework for autonomous systems.",
            "Central bank minutes signal cautious path for rate adjustments.",
            "Data-privacy watchdog opens consultation on model training consent.",
        ],
    }

    selected_headlines: list[str] = []
    for keyword, headlines in keyword_headlines.items():
        if keyword in normalized_query:
            selected_headlines.extend(headlines)

    if not selected_headlines:
        selected_headlines = [
            "Global investors watch macro data ahead of next risk-on cycle.",
            "Tech founders prioritize profitability over pure growth in 2026.",
            "Cross-border talent competition accelerates across AI startups.",
        ]

    return "\n".join(selected_headlines)
