# AI Evaluation Service - System Design

## Architecture Philosophy
Following the "Simplicity First" and "Surgical Changes" guidelines, the system is designed to be minimal but extensible. We separate data representation, core scoring logic, and I/O operations. This allows future engineers to easily swap out the CLI for a web API (like FastAPI) or add more complex scoring metrics without rewriting the entire system.

## File Structure & Responsibilities

```text
.
├── main.py
├── models.py
├── scoring.py
└── test_scoring.py
```

### 1. `models.py` (Data Structures)
**Purpose**: Defines the shape of our input and output data.
**Why**: By using Python `dataclasses` (or a similar typed structure), we enforce a strict schema. If another engineer wants to expose this as a FastAPI endpoint later, these models translate cleanly into Pydantic models.
**Contents**:
- `EvaluationItem`: Represents the input (id, prompt, reference_answer, model_answer).
- `ItemResult`: Represents the output for a single item (id, score, reason).
- `EvaluationSummary`: Represents the global summary (average score, total items, etc.).

### 2. `scoring.py` (Core Logic)
**Purpose**: Houses all deterministic evaluation rules.
**Why**: This is the most likely module to be extended. Currently, it holds simple string matching, but in the future, someone could add advanced tokenization, embedding comparisons, or configurable scoring strategies here. Keeping it pure means it is highly testable and agnostic to where the data comes from (CLI or API).
**Contents**:
- `normalize_text(text: str) -> str`: Lowercases and trims text.
- `compute_partial_score(ref: str, model: str) -> float`: Implements the fallback token-overlap metric.
- `evaluate_item(item: EvaluationItem) -> ItemResult`: Orchestrates normalization, missing data checks, and delegates to the appropriate scoring function.

### 3. `main.py` (Entry Point & I/O)
**Purpose**: Handles command-line arguments, file reading, and file writing.
**Why**: Keeps side effects (reading/writing to disk, printing to stdout) completely separated from the business logic in `scoring.py`. 
**Contents**:
- `run_evaluation(input_filepath: str, output_filepath: str)`: Reads the JSON, passes data to the scoring module, compiles the summary, and writes the output JSON.
- `if __name__ == "__main__":` block to parse CLI arguments using Python's built-in `argparse`.

### 4. `test_scoring.py` (Tests)
**Purpose**: Verifies that the scoring logic works exactly as intended under various edge cases.
**Why**: Defines our success criteria. As per the "Goal-driven execution" guideline, we will write these tests first to define the boundaries of exactly what works and what doesn't.
**Contents**:
- Tests for `normalize_text`.
- Tests for exact match scenarios.
- Tests for partial match scenarios.
- Tests for missing inputs.

## Extensibility 
- **Adding new metrics**: Create a new function in `scoring.py` and call it from `evaluate_item`. No other files need to change.
- **Migrating to API**: Because `main.py` is the only file that knows about the CLI, an engineer can create `api.py` (FastAPI), import `models.py` and `scoring.py`, and have a working web service immediately.
- **Dependency Management**: We will use standard library features (`json`, `dataclasses`, `argparse`) to keep the footprint as close to zero as possible. No external packages are strictly required except for a testing framework like `pytest` (optional, can fallback to `unittest`).

## Tradeoffs
- **Custom Built vs Library**: We are writing a custom token overlap function instead of using libraries like `nltk` or `scikit-learn`. This avoids heavy dependencies but sacrifices linguistic sophistication (like stemming or synonym matching). This tradeoff is intentional based on the requirement for a "simple deterministic" method.
