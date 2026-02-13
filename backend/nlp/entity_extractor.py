import spacy

nlp = spacy.load("ner_model")

def extract_entities(text):
    doc = nlp(text)
    return {ent.label_: ent.text for ent in doc.ents}