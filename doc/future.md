# Future Roadmap: Advanced Structural Text Analysis

## The "Grammar / Structure" Edge Case
Currently, the system uses deterministic rules like **Token Overlap**, **Keyword Inclusion**, and **Explicit Negation Checking**. This works excellently for catching direct contradictions (e.g., "The wrong answer is 4").

However, it has a limitation when dealing with **semantically incorrect grammar structures** that happen to contain the right keywords.
- **Example Prompt**: "What planet do humans live on?"
- **Reference**: "Earth"
- **Model Answer**: "Planet live on Earth."

Because the token "Earth" is present and no negation word is found, our deterministic fuzzy matcher awards a high score (`0.9`), completely unaware that "Planet live on Earth" is structurally nonsensical.

## Proposed Solution: Deep Syntactic Parsing

Because one of our core architectural constraints is **"Local, runnable, and zero heavy dependencies"**, we cannot solve this with simple string splitting. To fix this in the future, we must break the dependency constraint and introduce an NLP pipeline.

### Option A: `spaCy` (Dependency Parsing)
Introduce the `spacy` library and download the `en_core_web_sm` model. 
Using dependency parsing, we can check the grammatical relationship (subject-verb-object) between the tokens.
- We would verify that "Humans" is the subject of "live" and "Earth" is the object.
- If "Planet" is the subject of "live", we identify it as structurally incorrect and penalize the score.

### Option B: Local LLMs / Embeddings
Introduce `sentence-transformers` to compute dense vector embeddings.
- We embed the `reference_answer` (or an optimal phrasing of it) and compute cosine similarity against the `model_answer`.
- Structurally incorrect sentences will naturally map differently in the vector space compared to correct structures, yielding a lower similarity score.
- **Pros**: Extremely accurate context understanding.
- **Cons**: High computational cost, requires downloading heavy ML weights.

## Conclusion
Until these heavier text analysis tools are integrated, the scoring engine relies on keyword-level fuzzy matching, which sacrifices structural awareness in exchange for extreme speed and minimal overhead.
