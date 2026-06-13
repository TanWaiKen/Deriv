# AI Evaluation Service - Task Execution Plan

Following the "Goal-driven execution" guidelines, this document outlines the step-by-step plan for building the system. Each step includes a specific verification check to ensure we only proceed when the current outcome is verified.

## Phase 1: Setup & Core Scoring Logic

- [x] **Step 1: Setup project and models**
  - Create `models.py` with `dataclasses` for `EvaluationItem`, `ItemResult`, and `EvaluationSummary`.
  - **Verify**: Can instantiate an `EvaluationItem` locally and print it without errors.

- [x] **Step 2: Implement String Normalization**
  - Create `scoring.py` and implement `normalize_text(text: str) -> str`.
  - **Verify**: Create `test_scoring.py`. Write a test proving " Hello World " becomes "hello world". Test passes.

- [x] **Step 3: Implement Partial Match Logic**
  - Implement `compute_partial_score` using a simple deterministic method (e.g., set intersection of split words/tokens).
  - **Verify**: Add test in `test_scoring.py` proving partial overlap (e.g., "The answer is 4" vs "4") returns a score between 0.0 and 1.0. Test passes.

- [x] **Step 4: Implement Orchestration Logic**
  - Implement `evaluate_item(item: EvaluationItem) -> ItemResult` handling missing fields (0.0), exact matches (1.0), and delegating to partial matches.
  - **Verify**: Add tests in `test_scoring.py` proving an exact match returns 1.0, missing reference returns 0.0, and missing model answer returns 0.0. Tests pass.

## Phase 2: System I/O & Summarization

- [x] **Step 5: Implement Summary Calculation**
  - Implement a function to take a list of `ItemResult` objects and produce an `EvaluationSummary`.
  - **Verify**: Add a test proving averages, exact match counts, and zero counts are correctly calculated. Test passes.

- [x] **Step 6: Implement CLI Interface**
  - Create `main.py` using `argparse` to accept `--input` and `--output` flags. 
  - Read input JSON, deserialize to models, run evaluation, serialize results, and write output JSON.
  - **Verify**: Run `python main.py --input sample.json --output results.json` with the provided sample data. Confirm `results.json` is created and correctly formatted.

## Phase 3: Delivery & Polish

- [x] **Step 7: README & Run Instructions**
  - Create `README.md` containing run instructions, sample usage, and tradeoff notes as specified in the requirements.
  - **Verify**: A user can strictly copy-paste commands from the README to run the script and run the tests.

- [x] **Step 8: Final Review against Constraints**
  - Clean up any unused imports or dead code. Ensure Python built-ins were used, no external APIs are called, and the solution remains minimal.
  - **Verify**: "Surgical changes / Clean up your own mess" test - diffs show only required logic. "Would a senior engineer call this overcomplicated?" check passes.
