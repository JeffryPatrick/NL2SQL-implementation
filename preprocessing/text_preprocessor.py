import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import spacy

nlp = spacy.load('en_core_web_sm')

class TextPreprocessor:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.stop_words -= {"where", "from", "all", "show", "select"}

    def preprocess(self, text):
        text = text.lower()
        text = re.sub(r"[^\w\s><=]", " ", text)
        return " ".join(text.split())

    def tokenize(self, text):
        return [token.text for token in nlp(text)]

    def remove_stopwords(self, tokens):
        return [t for t in tokens if t not in self.stop_words]

    def lemmatize(self, tokens):
        return [self.lemmatizer.lemmatize(t) for t in tokens]