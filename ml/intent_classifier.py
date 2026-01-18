import json
import os
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer


class IntentClassifier:
    def __init__(self, data_path="ml/intent_data.json"):
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 3),
            stop_words="english",
            sublinear_tf=True
        )

        self.model = LogisticRegression(
            max_iter=3000,
            class_weight="balanced",
            solver="lbfgs"
        )

        self.data_path = data_path
        self.trained = False

    def load_data(self):
        with open(self.data_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        x, y = [], []
        for intent, queries in data.items():
            for q in queries:
                x.append(q.lower())
                y.append(intent)

        return x, y

    def train(self):
        x, y = self.load_data()
        x_vec = self.vectorizer.fit_transform(x)
        self.model.fit(x_vec, y)
        self.trained = True

    def predict(self, query, return_confidence=False):
        if not self.trained:
            self.train()

        vec = self.vectorizer.transform([query.lower()])
        probs = self.model.predict_proba(vec)[0]
        pred = self.model.classes_[np.argmax(probs)]

        if return_confidence:
            return pred, max(probs)

        return pred
