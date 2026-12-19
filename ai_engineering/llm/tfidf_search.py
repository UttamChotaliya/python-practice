"""A small TF-IDF search engine that demonstrates lexical retrieval."""

from collections import Counter
from math import log, sqrt
import re
from typing import Iterable


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


class TfIdfSearch:
    def __init__(self, documents: Iterable[str]):
        self.documents = list(documents)
        if not self.documents:
            raise ValueError("documents must not be empty")

        tokenized = [tokenize(document) for document in self.documents]
        document_frequency: Counter[str] = Counter()
        for tokens in tokenized:
            document_frequency.update(set(tokens))

        self.document_vectors = [
            self._vector(tokens, document_frequency) for tokens in tokenized
        ]

    def _vector(self, tokens: list[str], document_frequency: Counter[str]) -> dict[str, float]:
        counts = Counter(tokens)
        length = len(self.documents)
        vector = {
            term: (1 + log(count)) * log((length + 1) / (document_frequency[term] + 1)) + 1
            for term, count in counts.items()
        }
        norm = sqrt(sum(value * value for value in vector.values()))
        return {term: value / norm for term, value in vector.items()} if norm else {}

    def search(self, query: str, limit: int = 3) -> list[tuple[int, float, str]]:
        if limit < 1:
            raise ValueError("limit must be at least 1")

        document_frequency = Counter()
        for document in self.documents:
            document_frequency.update(set(tokenize(document)))

        query_vector = self._vector(tokenize(query), document_frequency)
        matches = []
        for index, document_vector in enumerate(self.document_vectors):
            score = sum(
                query_vector.get(term, 0.0) * value
                for term, value in document_vector.items()
            )
            matches.append((index, score, self.documents[index]))

        matches.sort(key=lambda item: (-item[1], item[0]))
        return matches[:limit]
