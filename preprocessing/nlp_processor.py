import spacy

nlp = spacy.load('en_core_web_sm')


class NLPProcessor:
    def process(self, text):
        return nlp(text)

    def pos_tags(self, doc):
        return [(t.text, t.pos_) for t in doc]

    def entities(self, doc):
        return [(e.text, e.label_) for e in doc.ents]

    def dependencies(self, doc):
        return [(t.text, t.dep_, t.head.text) for t in doc]
