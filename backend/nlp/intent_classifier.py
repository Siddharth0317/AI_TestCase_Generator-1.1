import os
import spacy

# Get absolute path of the intent_model folder
current_dir = os.path.dirname(__file__)
model_path = os.path.join(current_dir, "intent_model")

# Load model using full path
nlp = spacy.load(model_path)


def predict_intent(text):
    doc = nlp(text)
    scores = doc.cats
    return max(scores, key=scores.get)