from dataclasses import dataclass
from typing import List, Optional

@dataclass
class EvaluationItem:
    id: str
    prompt: str
    reference_answer: Optional[str]
    model_answer: Optional[str]

@dataclass
class ItemResult:
    id: str
    score: float
    reason: str

@dataclass
class EvaluationSummary:
    average_score: float
    number_of_items: int
    number_of_exact_matches: int
    number_of_failed_items: int
    items: List[ItemResult]
