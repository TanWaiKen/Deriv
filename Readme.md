# AI Evaluation Service

A lightweight, local Python service that evaluates answers from an AI assistant against expected answers for a set of prompts.

## How It Works
The service reads a JSON array of evaluation items. For each item, it normalizes the strings (lowercasing, trimming whitespace, and stripping basic punctuation), and checks for an exact match. If the match is not exact, it computes a partial score using token overlap (Jaccard similarity). Missing answers automatically receive a 0.0.

## Usage

### Prerequisites
- Python 3.8+ (No external dependencies required)

### Running the Evaluator
You can run the script via the command line, providing an input JSON file and a destination for the output JSON file.

```bash
python main.py --input sample.json --output results.json
```

**Input Format Example:**
```json
[
  {
    "id": "1",
    "prompt": "What is 2 + 2?",
    "reference_answer": "4",
    "model_answer": "The answer is 4."
  }
]
```

### Running Tests
The core scoring logic has been thoroughly unit-tested. To run the test suite:
```bash
python -m unittest tests/test_scoring.py
```

## Tradeoffs & Future Improvements

1. **Token Overlap vs LLM Scoring:**
   - *Tradeoff*: We used a deterministic set-intersection (Jaccard similarity) coupled with keyword/negation dictionaries.
   - *Reasoning*: This keeps the service 100% local, fast, and dependency-free.
   - *Next Improvement*: Our current rules do not check for structural grammar errors (e.g. "Planet live on Earth" passes keyword checks). Please read [doc/future.md](file:///c:/Users/tanwa/OneDrive/TWK%20developer/Documents/Deriv/doc/future.md) for a detailed roadmap on how to integrate `spaCy` or `sentence-transformers` for deep syntactic parsing and embeddings.

2. **Punctuation Normalization:**
   - *Tradeoff*: We aggressively strip basic punctuation (`.` `,` `!` `?`) during normalization. 
   - *Reasoning*: The token overlap logic fails heavily on trailing punctuation.

3. **Data Classes:**
   - *Tradeoff*: We used standard Python `dataclasses` instead of `pydantic`.
   - *Reasoning*: Keeps external dependencies at zero.

## Documentation
All architectural specifications and execution checklists are stored in the `doc/` directory:
- [requirement.md](file:///c:/Users/tanwa/OneDrive/TWK%20developer/Documents/Deriv/doc/requirement.md)
- [design.md](file:///c:/Users/tanwa/OneDrive/TWK%20developer/Documents/Deriv/doc/design.md)
- [task.md](file:///c:/Users/tanwa/OneDrive/TWK%20developer/Documents/Deriv/doc/task.md)
- [future.md](file:///c:/Users/tanwa/OneDrive/TWK%20developer/Documents/Deriv/doc/future.md)