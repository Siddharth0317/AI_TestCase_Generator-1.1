import spacy
from spacy.training.example import Example
from data.ner_data import TRAIN_DATA
import random

def train():
    nlp = spacy.blank("en")
    ner = nlp.add_pipe("ner")

    labels = ["ACTOR","ACTION","CONDITION"]
    for label in labels:
        ner.add_label(label)

    optimizer = nlp.begin_training()

    for i in range(40):
        random.shuffle(TRAIN_DATA)
        losses = {}

        for text, annotations in TRAIN_DATA:
            doc = nlp.make_doc(text)
            example = Example.from_dict(doc, annotations)
            nlp.update([example], sgd=optimizer, losses=losses)

        print(losses)

    nlp.to_disk("ner_model")
    print("NER model saved")

if __name__ == "__main__":
    train()