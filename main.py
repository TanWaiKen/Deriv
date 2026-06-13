import argparse
import json
import sys
from dataclasses import asdict
from models import EvaluationItem
from scoring import evaluate_item, summarize_results

def run_evaluation(input_filepath: str, output_filepath: str):
    try:
        with open(input_filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: Input file '{input_filepath}' not found.", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Input file '{input_filepath}' contains invalid JSON.", file=sys.stderr)
        sys.exit(1)

    items = []
    for row in data:
        item = EvaluationItem(
            id=str(row.get('id', '')),
            prompt=row.get('prompt', ''),
            reference_answer=row.get('reference_answer'),
            model_answer=row.get('model_answer')
        )
        items.append(item)

    results = []
    for item in items:
        results.append(evaluate_item(item))

    summary = summarize_results(results)

    # Write output
    output_data = asdict(summary)
    
    with open(output_filepath, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2)
        
    print(f"Evaluation complete. Summary written to {output_filepath}")
    print(f"Items processed: {summary.number_of_items}")
    print(f"Average score: {summary.average_score}")

def main():
    parser = argparse.ArgumentParser(description="AI Evaluation Service")
    parser.add_argument('--input', required=True, help="Path to input JSON file")
    parser.add_argument('--output', required=True, help="Path to output JSON file")
    
    args = parser.parse_args()
    run_evaluation(args.input, args.output)

if __name__ == "__main__":
    main()
