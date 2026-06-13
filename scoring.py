import re
from typing import List
from models import EvaluationItem, ItemResult, EvaluationSummary

def normalize_text(text: str) -> str:
    """Lowercases, trims whitespace, removes basic punctuation, and normalizes internal whitespace."""
    if not text:
        return ""
    text = text.lower().strip()
    # Remove basic punctuation
    text = re.sub(r'[^\w\s]', '', text)
    # Normalize multiple spaces to single space
    return re.sub(r'\s+', ' ', text)

NEGATION_WORDS = {"not", "wrong", "incorrect", "false", "bad", "no"}

def check_fuzzy_inclusion(ref: str, model: str) -> float:
    """
    Checks if all tokens of the reference are present in the model answer.
    If so, scans for explicit negation words.
    Returns 0.9 if found without negation, 0.0 if negation is found, or -1.0 if not fully found.
    """
    ref_tokens = set(ref.split())
    model_tokens = set(model.split())
    
    if ref_tokens.issubset(model_tokens):
        # The entire reference is contained in the model answer.
        # Check for negations.
        if model_tokens.intersection(NEGATION_WORDS):
            return 0.0
        return 0.9
        
    return -1.0

def evaluate_item(item: EvaluationItem) -> ItemResult:
    """Evaluates a single item according to the rules."""
    # Rule: Missing data
    if item.reference_answer is None or item.model_answer is None:
        return ItemResult(id=item.id, score=0.0, reason="Missing reference or model answer")
        
    ref_norm = normalize_text(item.reference_answer)
    model_norm = normalize_text(item.model_answer)
    
    # Rule: Both missing after normalization (edge case)
    if not ref_norm and not model_norm:
        return ItemResult(id=item.id, score=1.0, reason="Both answers empty after normalization")
        
    # Rule: Exact match
    if ref_norm == model_norm:
        return ItemResult(id=item.id, score=1.0, reason="Exact match")
        
    # Rule: Fuzzy Context Inclusion (High Confidence)
    fuzzy_score = check_fuzzy_inclusion(ref_norm, model_norm)
    if fuzzy_score == 0.9:
        return ItemResult(id=item.id, score=0.9, reason="Fuzzy inclusion (correct context)")
    elif fuzzy_score == 0.0:
        return ItemResult(id=item.id, score=0.0, reason="Fuzzy inclusion but negated context")
        
    # Fallback: Incorrect
    return ItemResult(id=item.id, score=0.0, reason="Incorrect")

def summarize_results(results: List[ItemResult]) -> EvaluationSummary:
    """Computes the final evaluation summary."""
    total_items = len(results)
    if total_items == 0:
        return EvaluationSummary(0.0, 0, 0, 0, [])
        
    total_score = sum(r.score for r in results)
    exact_matches = sum(1 for r in results if r.score == 1.0)
    failed_items = sum(1 for r in results if r.score == 0.0)
    
    return EvaluationSummary(
        average_score=round(total_score / total_items, 2),
        number_of_items=total_items,
        number_of_exact_matches=exact_matches,
        number_of_failed_items=failed_items,
        items=results
    )
