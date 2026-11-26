"""TF-IDF + Multinomial Naive Bayes classifier and evaluation suite."""

from collections import Counter, defaultdict
import math
from typing import Iterable

from .dataset import LEGAL_DOMAIN_GUIDANCE, TRAINING_SAMPLES
from .preprocessor import preprocess_text


class LegalQueryClassifier:
    """Supervised text classifier for routing natural-language legal queries."""

    def __init__(self, alpha: float = 0.15):
        self.alpha = alpha
        self.classes_: list[str] = []
        self.vocab_: dict[str, int] = {}
        self.idf_: dict[str, float] = {}
        self.class_priors_: dict[str, float] = {}
        self.token_log_probs_: dict[str, dict[str, float]] = {}
        self.unknown_log_probs_: dict[str, float] = {}
        self.is_fitted = False

    def fit(self, samples: Iterable[tuple[str, str]] | None = None) -> "LegalQueryClassifier":
        data = list(samples) if samples is not None else list(TRAINING_SAMPLES)
        if not data:
            raise ValueError("Training dataset cannot be empty.")

        tokenized_docs = [(preprocess_text(text), label) for text, label in data]
        doc_count = len(tokenized_docs)

        doc_freq: Counter[str] = Counter()
        class_counts: Counter[str] = Counter()
        for tokens, label in tokenized_docs:
            class_counts[label] += 1
            for tok in set(tokens):
                doc_freq[tok] += 1

        self.classes_ = sorted(class_counts.keys())
        self.vocab_ = {tok: idx for idx, tok in enumerate(sorted(doc_freq.keys()))}
        vocab_size = len(self.vocab_)

        self.idf_ = {
            tok: math.log((1 + doc_count) / (1 + df)) + 1.0
            for tok, df in doc_freq.items()
        }

        class_tfidf_sums: dict[str, defaultdict[str, float]] = {
            c: defaultdict(float) for c in self.classes_
        }
        class_total_weight: dict[str, float] = {c: 0.0 for c in self.classes_}

        for tokens, label in tokenized_docs:
            if not tokens:
                continue
            tf = Counter(tokens)
            length = len(tokens)
            for tok, count in tf.items():
                weight = (count / length) * self.idf_.get(tok, 1.0)
                class_tfidf_sums[label][tok] += weight
                class_total_weight[label] += weight

        self.class_priors_ = {
            c: math.log(class_counts[c] / doc_count) for c in self.classes_
        }

        self.token_log_probs_ = {}
        self.unknown_log_probs_ = {}
        for c in self.classes_:
            denom = class_total_weight[c] + self.alpha * max(vocab_size, 1)
            self.token_log_probs_[c] = {
                tok: math.log((class_tfidf_sums[c][tok] + self.alpha) / denom)
                for tok in self.vocab_
            }
            self.unknown_log_probs_[c] = math.log(self.alpha / denom)

        self.is_fitted = True
        return self

    def predict_proba(self, query: str) -> dict[str, float]:
        if not self.is_fitted:
            self.fit()

        tokens = preprocess_text(query)
        scores: dict[str, float] = {}
        for c in self.classes_:
            score = self.class_priors_[c]
            for tok in tokens:
                score += self.token_log_probs_[c].get(tok, self.unknown_log_probs_[c])
            scores[c] = score

        max_score = max(scores.values())
        exp_scores = {c: math.exp(s - max_score) for c, s in scores.items()}
        total = sum(exp_scores.values()) or 1.0
        return {c: round(v / total, 4) for c, v in exp_scores.items()}

    def analyze(self, query: str) -> dict:
        if not query or not query.strip():
            raise ValueError("Query text must not be empty.")

        probs = self.predict_proba(query)
        ranked = sorted(probs.items(), key=lambda x: x[1], reverse=True)
        top_category, confidence = ranked[0]
        guidance = LEGAL_DOMAIN_GUIDANCE.get(
            top_category,
            {"statute": "General Civil / Statutory Review", "next_steps": []},
        )

        return {
            "query": query.strip(),
            "tokens": preprocess_text(query, include_bigrams=False),
            "predicted_category": top_category,
            "confidence": confidence,
            "top_predictions": [
                {"category": cat, "probability": prob} for cat, prob in ranked[:3]
            ],
            "relevant_statute": guidance["statute"],
            "recommended_next_steps": guidance["next_steps"],
            "disclaimer": "Educational legal-awareness guidance only; consult a licensed advocate for formal legal advice.",
        }

    @classmethod
    def evaluate_stratified_split(cls, test_ratio: float = 0.2) -> dict:
        """Evaluate model on a deterministic stratified split across every legal category."""
        by_class: dict[str, list[tuple[str, str]]] = defaultdict(list)
        for text, label in TRAINING_SAMPLES:
            by_class[label].append((text, label))

        train_set: list[tuple[str, str]] = []
        test_set: list[tuple[str, str]] = []
        for label, items in sorted(by_class.items()):
            split_idx = max(1, int(len(items) * (1 - test_ratio)))
            train_set.extend(items[:split_idx])
            test_set.extend(items[split_idx:])

        model = cls().fit(train_set)
        tp: Counter[str] = Counter()
        fp: Counter[str] = Counter()
        fn: Counter[str] = Counter()
        correct = 0

        for text, expected in test_set:
            predicted = model.analyze(text)["predicted_category"]
            if predicted == expected:
                correct += 1
                tp[expected] += 1
            else:
                fp[predicted] += 1
                fn[expected] += 1

        per_class = {}
        f1_scores = []
        for c in model.classes_:
            precision = tp[c] / (tp[c] + fp[c]) if (tp[c] + fp[c]) > 0 else 0.0
            recall = tp[c] / (tp[c] + fn[c]) if (tp[c] + fn[c]) > 0 else 0.0
            f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0
            f1_scores.append(f1)
            per_class[c] = {
                "precision": round(precision, 4),
                "recall": round(recall, 4),
                "f1": round(f1, 4),
            }

        accuracy = correct / len(test_set) if test_set else 0.0
        macro_f1 = sum(f1_scores) / len(f1_scores) if f1_scores else 0.0
        return {
            "train_samples": len(train_set),
            "test_samples": len(test_set),
            "accuracy": round(accuracy, 4),
            "macro_f1": round(macro_f1, 4),
            "per_class": per_class,
        }
