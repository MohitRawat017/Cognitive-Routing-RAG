# AI Engineering Assignment: Bot Persona Routing & Orchestration

This repository implements a multi-agent system covering vector-based semantic routing, generative graphs, and combat orchestration pipelines. The project is split into three phases and integrated into a unified pipeline.

## Project Structure

```text
.
├── main.py                # Main entry point unifying all phases
├── run_phase1.py          # Demo script for Phase 1
├── run_phase2.py          # Demo script for Phase 2
├── run_phase3.py          # Demo script for Phase 3
├── src/                   # Core application logic (Routing, Graph, Orchestration)
├── tests/                 # Pytest validation test suites
├── plan/                  # Planning and design documents
├── pyproject.toml         # Project configuration
├── requirements.txt       # Python dependencies
└── .env                   # Environment variables (e.g., OPENAI_API_KEY)
```

## Setup & Installation

1. **Python Environment**: Ensure you have Python 3.12+ installed. Create and activate a virtual environment.
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Environment Variables**:
   Create a `.env` file in the root directory and add your API credentials:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## Architecture & Execution

### Phase 1: Semantic Routing
Implements vector-based persona routing to classify incoming texts to the correct bot persona.
* **Run Demo**: `python run_phase1.py`
* **Run Tests**: `pytest tests/test_phase1.py -v`

### Phase 2: Generative Graph
Implements a LangGraph-based agent pipeline that generates context-aware, persona-specific responses.
* **Run Demo**: `python run_phase2.py`
* **Run Tests**: `pytest tests/test_phase2.py -v`

### Phase 3: Combat Orchestration
Composes Phase 1 and Phase 2 architectures. Utilizes similarity thresholds to seamlessly orchestrate multi-agent responses based on the routed intent.
* **Run Demo**: `python run_phase3.py`
* **Run Tests**: `pytest tests/test_phase3.py -v`

### Full Pipeline Application
The `main.py` entry point ties all systems together.
* **Run Complete Pipeline**: `python main.py`

## Running Tests

To run the full validation test suite across all phases:
```bash
pytest -v
```
