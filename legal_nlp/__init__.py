"""NLP preprocessing, classification, and evaluation package for ML-Based Digital Lawyer."""

from .classifier import LegalQueryClassifier
from .preprocessor import preprocess_text

__all__ = ["LegalQueryClassifier", "preprocess_text"]
