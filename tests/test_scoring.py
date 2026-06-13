import unittest
from models import EvaluationItem
from scoring import normalize_text, evaluate_item, summarize_results

class TestScoring(unittest.TestCase):
    
    def test_normalize_text(self):
        self.assertEqual(normalize_text("  Hello  World!  "), "hello world")
        # Notice we did simple lower and strip, plus space normalization
        self.assertEqual(normalize_text("  Hello \t World!  "), "hello world")
        self.assertEqual(normalize_text(None), "")

    def test_exact_match(self):
        item = EvaluationItem(id="1", prompt="What is 2+2?", reference_answer=" 4 ", model_answer="4")
        result = evaluate_item(item)
        self.assertEqual(result.score, 1.0)
        self.assertEqual(result.reason, "Exact match")

    def test_fallback_incorrect(self):
        # We need an example that doesn't trigger fuzzy inclusion.
        # "Planet Earth" vs "Humans live on the blue marble" (wait, fuzzy needs ALL ref tokens)
        # "Planet Earth" vs "Humans live on Earth" (missing "Planet") -> fuzzy inclusion is False
        item = EvaluationItem(id="2", prompt="What planet?", reference_answer="Planet Earth", model_answer="Humans live on Earth")
        result = evaluate_item(item)
        self.assertEqual(result.score, 0.0)
        self.assertEqual(result.reason, "Incorrect")

    def test_fuzzy_inclusion_positive(self):
        item = EvaluationItem(id="4", prompt="What is 2+2?", reference_answer="4", model_answer="The answer is 4")
        result = evaluate_item(item)
        self.assertEqual(result.score, 0.9)
        self.assertEqual(result.reason, "Fuzzy inclusion (correct context)")

    def test_fuzzy_inclusion_negative(self):
        item = EvaluationItem(id="5", prompt="What is 2+2?", reference_answer="4", model_answer="The wrong answer is 4")
        result = evaluate_item(item)
        self.assertEqual(result.score, 0.0)
        self.assertEqual(result.reason, "Fuzzy inclusion but negated context")

    def test_missing_data(self):
        item = EvaluationItem(id="3", prompt="Hi", reference_answer=None, model_answer="Hello")
        result = evaluate_item(item)
        self.assertEqual(result.score, 0.0)
        self.assertEqual(result.reason, "Missing reference or model answer")

    def test_summarize_results(self):
        item1 = EvaluationItem(id="1", prompt="q", reference_answer="a", model_answer="a") # score 1.0
        item2 = EvaluationItem(id="2", prompt="q", reference_answer="a", model_answer="b") # score 0.0
        r1 = evaluate_item(item1)
        r2 = evaluate_item(item2)
        
        summary = summarize_results([r1, r2])
        self.assertEqual(summary.average_score, 0.5)
        self.assertEqual(summary.number_of_items, 2)
        self.assertEqual(summary.number_of_exact_matches, 1)
        self.assertEqual(summary.number_of_failed_items, 1)

if __name__ == '__main__':
    unittest.main()
