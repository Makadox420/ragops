from __future__ import annotations

import json

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .config import ROOT


class Retriever:
    def __init__(self) -> None:
        self.documents = json.loads((ROOT / "data" / "knowledge.json").read_text())
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
        self.matrix = self.vectorizer.fit_transform([d["title"] + " " + d["text"] for d in self.documents])

    def search(self, query: str, top_k: int = 2) -> list[dict]:
        vector = self.vectorizer.transform([query])
        scores = cosine_similarity(vector, self.matrix)[0]
        indexes = scores.argsort()[::-1][:top_k]
        return [{**self.documents[i], "score": float(scores[i])} for i in indexes]
