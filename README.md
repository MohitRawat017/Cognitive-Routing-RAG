# Cognitive Routing RAG — Persona Routing & Multi-Agent Orchestration

A three-phase Python project that routes a social post to the right bot
persona, generates an opinionated response with a LangGraph workflow, and runs
multi-bot "combat" orchestration. It was built as an AI engineering assignment.

## How the phases fit together

```text
Phase 1: Semantic routing
  post text -> embeddings (all-MiniLM-L6-v2) -> in-memory Chroma store
            -> cosine similarity against 3 personas -> bots above threshold

Phase 2: Generative graph (LangGraph)
  decide_search -> web_search (mock headlines) -> draft_post
  Uses ChatGroq (llama-3.3-70b-versatile) when GROQ_API_KEY is set;
  otherwise uses a deterministic offline fallback.

Phase 3: Combat orchestration
  Phase 1 router selects bots -> Phase 2 generates one post per matched bot
```

The three personas are defined in `src/personas.py`:

| Bot ID | Name | Stance |
|---|---|---|
| `A` | Tech Maximalist | Pro-automation, "ship it now" |
| `B` | Human-Centric Skeptic | Job security, ethical rollout |
| `C` | Balanced Pragmatist | Tradeoffs, reskilling, governance |

## Project structure

```text
Cognitive-Routing-RAG/
├── main.py                # Placeholder entry point (prints a greeting)
├── run_phase1.py          # Demo: route the sample post to bots
├── run_phase2.py          # Demo: generate one structured post for Bot A
├── run_phase3.py          # Demo: run combat orchestration on the sample post
├── src/
│   ├── personas.py        # Persona definitions
│   ├── vector_store.py    # In-memory Chroma store + MiniLM embeddings
│   ├── router.py          # Cosine-similarity routing (default threshold 0.85)
│   ├── tools.py           # Mock search tool with hardcoded headlines
│   ├── graph.py           # LangGraph 3-node generation workflow
│   ├── combat.py          # Phase 1 + Phase 2 orchestration
│   └── utils.py
├── tests/                 # pytest suites for phases 1-3
├── requirements.txt
├── pyproject.toml
└── .env.example           # Optional GROQ_API_KEY
```

## Requirements

- Python 3.12+ (`.python-version` is `3.12`)
- `requirements.txt` installs LangChain, LangGraph, Chroma, sentence-transformers,
  and pydantic. The first run downloads the
  `sentence-transformers/all-MiniLM-L6-v2` embedding model from Hugging Face.
- Optional: `GROQ_API_KEY` for live LLM generation in Phases 2 and 3. Without
  it, the graph uses the built-in offline fallback and still passes the tests.
  The web search tool is a mock and does not call a live search engine.

## Setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt

# Optional: create .env from .env.example and set GROQ_API_KEY
```

## Usage

Run scripts from the repository root:

```bash
python run_phase1.py    # Phase 1: route sample post to matching personas
python run_phase2.py    # Phase 2: generate a structured post for Bot A
python run_phase3.py    # Phase 3: combat run on the sample post
python main.py          # Currently a placeholder greeting (see Limitations)
```

## Tests

```bash
pytest -v
```

- `tests/test_phase1.py` — vector store, routing and threshold behavior
- `tests/test_phase2.py` — mock search tool and structured post output
- `tests/test_phase3.py` — combat output shape, limits, and threshold monotonicity

## API-free behavior and limitations

- **Offline fallback:** when `GROQ_API_KEY` is not set, `src/graph.py` uses
  fixed templates instead of calling Groq. Live runs need network access and a
  valid Groq API key.
- **Mock search:** `src/tools.py` returns hardcoded headlines keyed by keywords
  (`ai`, `crypto`, `market`, `ev`, `energy`, `policy`); it is not a real
  SearxNG integration.
- **`main.py` is a placeholder:** it prints `Hello from assignment-2!` and does
  not run the phases. Use `run_phase1.py`, `run_phase2.py`, and `run_phase3.py`.
- **In-memory vector store:** the Chroma collection is rebuilt on each process
  start from the three persona definitions.
- **Assignment origin:** the code and tests follow the assignment's output
  contracts (for example 1-character bot IDs and a 280-character post limit).
- **No license file** is present in this repository.

## License

No license file is included. Add a license before distributing or reusing the
code.
