"""LangGraph workflow for Phase 2 autonomous content generation."""

from __future__ import annotations

import os
from typing import Any, TypedDict

from langchain_groq import ChatGroq
from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel, ConfigDict, Field

from src.personas import PERSONAS
from src.tools import mock_searxng_search


class SearchDecision(BaseModel):
    """Structured output for topic and query planning."""

    topic: str = Field(min_length=3, max_length=80)
    search_query: str = Field(min_length=3, max_length=120)


class FinalPostOutput(BaseModel):
    """Strict final JSON shape required by the assignment."""

    model_config = ConfigDict(extra="forbid")

    bot_id: str = Field(min_length=1, max_length=1)
    topic: str = Field(min_length=3, max_length=80)
    post_content: str = Field(min_length=1, max_length=280)


class GraphState(TypedDict):
    """State passed between the three graph nodes."""

    bot_id: str
    bot_name: str
    persona: str
    topic: str
    search_query: str
    search_results: str
    post_content: str


class _FallbackStructuredRunner:
    """Offline structured-output runner used when GROQ_API_KEY is absent."""

    def __init__(self, schema: type[BaseModel]) -> None:
        self._schema = schema

    def invoke(self, prompt: str) -> BaseModel:
        if self._schema is SearchDecision:
            return SearchDecision(topic="AI automation", search_query="ai model releases automation")

        bot_id = _extract_bot_id(prompt)
        topic = _extract_topic(prompt)
        post = _draft_fallback_post(bot_id=bot_id, topic=topic)
        return FinalPostOutput(bot_id=bot_id, topic=topic, post_content=post)


class _FallbackLLM:
    """Minimal local model interface supporting with_structured_output."""

    def with_structured_output(self, schema: type[BaseModel]) -> _FallbackStructuredRunner:
        return _FallbackStructuredRunner(schema=schema)


def _extract_bot_id(prompt: str) -> str:
    """Extract bot identifier from a prompt string."""
    for line in prompt.splitlines():
        if line.strip().startswith("Bot ID:"):
            value = line.split(":", maxsplit=1)[1].strip()
            if value:
                return value
    return "A"


def _extract_topic(prompt: str) -> str:
    """Extract topic text from a prompt string."""
    for line in prompt.splitlines():
        if line.strip().startswith("Topic:"):
            value = line.split(":", maxsplit=1)[1].strip()
            if value:
                return value
    return "AI automation"


def _draft_fallback_post(bot_id: str, topic: str) -> str:
    """Create deterministic opinionated posts for local/test execution."""
    templates: dict[str, str] = {
        "A": f"{topic} is inevitable. If AI can replace junior dev grunt work, ship it now and redeploy talent to harder problems.",
        "B": f"{topic} without worker protections is reckless. Automation should assist juniors, not erase their career ladder.",
        "C": f"{topic} can work if firms pair automation with reskilling. Move faster, but measure social impact every quarter.",
    }
    return templates.get(bot_id, templates["C"])[:280]


def _build_llm() -> Any:
    """Build the chat model for structured generation."""
    if not os.getenv("GROQ_API_KEY", "").strip():
        return _FallbackLLM()

    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.4,
        max_retries=2,
    )


def _get_persona_by_id(bot_id: str) -> dict[str, str]:
    """Return persona metadata for a bot id."""
    for persona in PERSONAS:
        if persona["bot_id"] == bot_id:
            return persona
    raise ValueError(f"Unknown bot_id: {bot_id}")


def _build_graph(llm: Any):
    """Create and compile the 3-node LangGraph workflow."""

    def decide_search(state: GraphState) -> dict[str, str]:
        """Decide a topic and search query based on the bot persona."""
        prompt = (
            "You are planning one social post.\n"
            f"Bot ID: {state['bot_id']}\n"
            f"Bot Name: {state['bot_name']}\n"
            f"Persona: {state['persona']}\n"
            "Return a concise topic and search query."
        )
        planner = llm.with_structured_output(SearchDecision)
        decision = planner.invoke(prompt)
        return {"topic": decision.topic, "search_query": decision.search_query}

    def web_search(state: GraphState) -> dict[str, str]:
        """Run the required mock search tool with the chosen query."""
        headlines = mock_searxng_search.invoke({"query": state["search_query"]})
        return {"search_results": str(headlines)}

    def draft_post(state: GraphState) -> dict[str, str]:
        """Draft final opinionated post using search context and persona."""
        prompt = (
            "Write one highly opinionated social post under 280 characters.\n"
            f"Bot ID: {state['bot_id']}\n"
            f"Bot Name: {state['bot_name']}\n"
            f"Persona: {state['persona']}\n"
            f"Topic: {state['topic']}\n"
            f"Research Headlines:\n{state['search_results']}\n"
            "Return strict JSON fields: bot_id, topic, post_content."
        )
        drafter = llm.with_structured_output(FinalPostOutput)
        output = drafter.invoke(prompt)
        return {
            "bot_id": output.bot_id,
            "topic": output.topic,
            "post_content": output.post_content[:280],
        }

    graph = StateGraph(GraphState)
    graph.add_node("decide_search", decide_search)
    graph.add_node("web_search", web_search)
    graph.add_node("draft_post", draft_post)

    graph.add_edge(START, "decide_search")
    graph.add_edge("decide_search", "web_search")
    graph.add_edge("web_search", "draft_post")
    graph.add_edge("draft_post", END)

    return graph.compile()


def generate_bot_post(bot_id: str) -> dict[str, str]:
    """Generate a strict JSON-ready post for the requested bot id."""
    persona = _get_persona_by_id(bot_id)
    llm = _build_llm()
    compiled_graph = _build_graph(llm=llm)

    initial_state: GraphState = {
        "bot_id": persona["bot_id"],
        "bot_name": persona["bot_name"],
        "persona": persona["persona"],
        "topic": "",
        "search_query": "",
        "search_results": "",
        "post_content": "",
    }

    final_state = compiled_graph.invoke(initial_state)
    strict_output = FinalPostOutput(
        bot_id=final_state["bot_id"],
        topic=final_state["topic"],
        post_content=final_state["post_content"][:280],
    )
    return strict_output.model_dump()
