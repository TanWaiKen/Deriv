# AI Evaluation Service - Requirements

## Overview
A lightweight, local service designed to evaluate AI assistant answers against expected answers for a predefined set of prompts. The tool scores model outputs and returns a short summary, intended for testing prompt/response quality before releasing AI features.

## Core Features
1. **Input Handling**: Accept a list of evaluation items in JSON format. Each item must contain:
   - `id`: Unique identifier
   - `prompt`: The question or instruction
   - `reference_answer`: The expected correct answer
   - `model_answer`: The actual output from the AI
2. **Scoring Engine**: Score each model answer against the reference answer using clear, deterministic rules.
3. **Result Generation**: Provide a per-item breakdown and a global summary.
4. **Edge Case Handling**: Cleanly handle missing fields or unexpected inputs.

## Scoring Rules
- **Normalization**: All text must be lowercased and trimmed of leading/trailing whitespace before comparison.
- **Exact Match**: If normalized strings are identical, award a score of `1.0`.
- **Partial Match**: If not exact, compute a partial score between `0.0` and `1.0` using a simple deterministic similarity method (e.g., token/word overlap).
- **Missing Data**: If either `reference_answer` or `model_answer` is missing, award a score of `0.0`.

## Output Specifications
### Per-Item Results
Each evaluated item must return:
- `id`: The item identifier
- `score`: The computed float value (0.0 to 1.0)
- `short reason`: A brief explanation of the score (e.g., "Exact match", "Missing model answer", "Partial token overlap")

### Overall Summary
The final output must include an aggregation:
- `average score`: Mean of all item scores
- `number of items`: Total processed
- `number of exact matches`: Count of items scoring exactly 1.0
- `number of failed items`: Count of items scoring exactly 0.0

## Technical Constraints & Guidelines (Do's and Don'ts)

### Do's
- **Use Python**: The solution must be written entirely in Python.
- **Keep it Simple**: Choose either a minimal CLI script (reading JSON files) or a tiny FastAPI POST endpoint. Avoid unnecessary layers of abstraction.
- **Make it Extensible**: Write clean, modular code as if another engineer will maintain or expand it later.
- **Include Tests**: Provide at least 2 small automated tests (e.g., `pytest` or `unittest`). If time is strictly limited, provide clear manual test instructions.
- **Document Usage**: Include a short README detailing how to run the code, along with notes on tradeoffs or future improvements.

### Don'ts
- **No External LLM APIs**: Do not call OpenAI, Anthropic, or any other external API to evaluate the text.
- **No Over-Engineering**: Do not build complex databases, authentication, or elaborate architectures. Keep it localized and runnable out-of-the-box.
- **No "AI-based" Scoring**: Rely strictly on deterministic algorithms (e.g., exact match, token overlap). Do not use embeddings or ML models for scoring.

## Deliverables
1. Runnable Python code (CLI or API).
2. `README.md` containing run instructions, tradeoffs, and potential improvements.
3. Automated tests (or well-documented manual testing steps).
