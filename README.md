# ML-Based Digital Lawyer

An AI-powered legal query analysis and classification system built with **Python** and **Machine Learning** (NLP text preprocessing, TF-IDF vectorization, Multinomial Naive Bayes classification, and model evaluation).

> **Disclaimer:** This project is built for educational and preliminary legal-awareness purposes and does not constitute formal legal advice.

## Features

- **NLP Text Preprocessing Pipeline**: Lowercasing, punctuation & digit normalization, stopword filtering, and unigram + bigram tokenization (`legal_nlp/preprocessor.py`).
- **ML Query Classifier**: Custom TF-IDF + Laplace-smoothed Multinomial Naive Bayes classifier (`legal_nlp/classifier.py`) trained across 7 legal domains:
  - Consumer Protection
  - Cyber Law & IT Act
  - Employment & Labour
  - Tenancy & Property
  - Contract & Commercial
  - Family & Civil Disputes
  - Traffic & Motor Vehicles
- **Model Evaluation Suite**: Stratified train/test evaluation reporting accuracy, per-class precision/recall/F1, and macro-F1 score.
- **Dual Interface**: Interactive local Web UI (`python app.py`) and CLI (`python cli.py`).

## Project Structure

```text
ML-Based-Digital-Lawyer/
├── app.py                   # Web server & interactive legal query analyzer UI
├── cli.py                   # Interactive CLI & evaluation runner
├── legal_nlp/
│   ├── __init__.py
│   ├── preprocessor.py      # Tokenization, normalization, stopword removal, n-grams
│   ├── dataset.py           # Labeled legal query dataset & domain guidance
│   └── classifier.py        # TF-IDF + Naive Bayes model & evaluation metrics
├── tests/
│   └── test_classifier.py   # Unit tests for NLP preprocessing & model metrics
└── requirements.txt
```

## Quick Start

```bash
# Run automated unit tests
python -m unittest discover -s tests -v

# Evaluate model accuracy in terminal
python cli.py --eval

# Run interactive CLI query analyzer
python cli.py --query "My landlord is refusing to return my security deposit"

# Start local Web UI at http://127.0.0.1:8080
python app.py
```

## Author

**Jeet Shah** — [GitHub](https://github.com/jeet9108) · [LinkedIn](https://www.linkedin.com/in/jeet-shah-341b68318/)
