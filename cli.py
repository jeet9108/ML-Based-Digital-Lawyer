"""CLI interface for ML-Based Digital Lawyer."""

import argparse
import json

from legal_nlp.classifier import LegalQueryClassifier


def main() -> None:
    parser = argparse.ArgumentParser(description="ML-Based Digital Lawyer CLI")
    parser.add_argument("--query", "-q", type=str, help="Legal query to analyze")
    parser.add_argument("--eval", action="store_true", help="Run stratified evaluation metrics")
    args = parser.parse_args()

    if args.eval:
        metrics = LegalQueryClassifier.evaluate_stratified_split()
        print(json.dumps(metrics, indent=2))
        return

    clf = LegalQueryClassifier().fit()
    if args.query:
        result = clf.analyze(args.query)
        print(json.dumps(result, indent=2))
        return

    print("ML-Based Digital Lawyer (type 'exit' to quit)\n")
    while True:
        user_input = input("Describe your legal issue > ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break
        if not user_input:
            continue
        res = clf.analyze(user_input)
        print(f"\nCategory : {res['predicted_category']} ({res['confidence'] * 100:.1f}% confidence)")
        print(f"Statute  : {res['relevant_statute']}")
        print("Next steps:")
        for step in res["recommended_next_steps"]:
            print(f"  - {step}")
        print()


if __name__ == "__main__":
    main()
