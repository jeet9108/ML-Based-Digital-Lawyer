"""Text preprocessing utilities for legal query analysis."""

import re

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "been", "being", "by", "can",
    "could", "did", "do", "does", "for", "from", "had", "has", "have", "he",
    "her", "here", "him", "his", "how", "i", "if", "in", "into", "is", "it",
    "its", "me", "my", "no", "not", "of", "on", "or", "our", "out", "she",
    "should", "so", "some", "that", "the", "their", "them", "then", "there",
    "these", "they", "this", "to", "up", "was", "we", "were", "what", "when",
    "where", "which", "who", "will", "with", "would", "you", "your",
}

SUFFIX_RULES = (
    ("ations", "ate"),
    ("ation", "ate"),
    ("ments", "ment"),
    ("ing", ""),
    ("ed", ""),
    ("ies", "y"),
    ("es", ""),
    ("s", ""),
)


def _light_stem(token: str) -> str:
    if len(token) <= 4:
        return token
    for suffix, replacement in SUFFIX_RULES:
        if token.endswith(suffix) and len(token) - len(suffix) >= 3:
            return token[: -len(suffix)] + replacement
    return token


def preprocess_text(text: str, include_bigrams: bool = True) -> list[str]:
    """Normalize, tokenize, remove stopwords, lightly stem, and add bigrams."""
    if not text or not isinstance(text, str):
        return []

    cleaned = text.lower()
    cleaned = re.sub(r"[^a-z\s]", " ", cleaned)
    raw_tokens = cleaned.split()

    unigrams = [
        _light_stem(tok)
        for tok in raw_tokens
        if len(tok) > 1 and tok not in STOPWORDS
    ]

    if not include_bigrams or len(unigrams) < 2:
        return unigrams

    bigrams = [f"{unigrams[i]}_{unigrams[i + 1]}" for i in range(len(unigrams) - 1)]
    return unigrams + bigrams
