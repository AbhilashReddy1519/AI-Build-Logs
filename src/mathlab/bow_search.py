import json
import re
from pathlib import Path

import numpy as np

from mathlab.vectors import normalize_rows

path = Path(__file__).resolve().parent


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z]+", text.lower())


def build_vocab(docs: list[str]) -> dict[str, int]:
    words = sorted({w for d in docs for w in tokenize(d)})
    file = path / "BagOfWords.json"
    file.write_text(
        json.dumps({w: i for i, w in enumerate(words)}, indent=2), encoding="utf-8"
    )
    return {w: i for i, w in enumerate(words)}


def vectorize(text: str, vocab: dict[str, int]) -> np.ndarray:
    v = np.zeros(len(vocab))
    for w in tokenize(text):
        if w in vocab:
            v[vocab[w]] += 1
    return v


class SearchIndex:
    def __init__(self, docs: list[str]) -> None:
        self.docs = docs
        self.vocab = build_vocab(docs)
        matrix = np.stack([vectorize(d, self.vocab) for d in docs])
        self.matrix = normalize_rows(matrix)

    def search(self, query: str, k: int = 3) -> list[tuple[int, float]]:
        q = vectorize(query, self.vocab)
        n = np.linalg.norm(q)
        if n == 0:
            return []
        q = q / n
        scores = self.matrix @ q  # or np.dot(self.matrix, q)
        order = np.argsort(scores)[::-1][:k]
        return [(int(i), float(scores[i])) for i in order if scores[i] > 0]
