import nltk


def ensure_nltk_resources():
    resources = [
        "punkt",
        "punkt_tab",
        "stopwords",
        "wordnet",
        "averaged_perceptron_tagger",
    ]

    for r in resources:
        try:
            nltk.data.find(r)
        except LookupError:
            nltk.download(r)
