import json
from sklearn.linear_model import LogisticRegression
# from ml.vectorizer import vectorizer
from sklearn.feature_extraction.text import TfidfVectorizer


class IntentClassifier:
    def __init__(self, data_path="ml\intent_data.json"):
        self.vectorizer = TfidfVectorizer()
        self.model = LogisticRegression(max_iter=2000)
        self.data_path = data_path
        self.trained = False

    def load_data(self):
        with open(self.data_path, "r") as f:
            data = json.load(f)

        x, y = [], []
        for intent, queries in data.items():
            for q in queries:
                x.append(q)
                y.append(intent)

        return x, y

    def train(self):
        x, y = self.load_data()
        x_vec = self.vectorizer.fit_transform(x)
        self.model.fit(x_vec, y)
        self.trained = True

    def predict(self, query):
        if not self.trained:
            self.train()
        vec = self.vectorizer.transform([query])
        return self.model.predict(vec)[0]
