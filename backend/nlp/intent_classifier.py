import spacy

nlp = spacy.load("intent_model")

def predict_intent(text):
    doc = nlp(text)
    return max(doc.cats, key=doc.cats.get)