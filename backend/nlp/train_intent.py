import spacy
from spacy.training.example import Example
from data.intent_data import TRAIN_DATA
import random

def train():
    nlp = spacy.blank("en")
    textcat = nlp.add_pipe("textcat")

    textcat.add_label("LOGIN")
    textcat.add_label("REGISTER")
    textcat.add_label("SEARCH")
    textcat.add_label("CRUD")

    optimizer = nlp.begin_training()

    for i in range(30):
        random.shuffle(TRAIN_DATA)
        losses = {}

        for text, annotations in TRAIN_DATA:
            doc = nlp.make_doc(text)
            example = Example.from_dict(doc, annotations)
            nlp.update([example], sgd=optimizer, losses=losses)

        print(losses)

    nlp.to_disk("intent_model")
    print("Intent model saved")

if __name__ == "__main__":
    train()