import spacy
import random
from spacy.training.example import Example
from data.ner_data import TRAIN_DATA


def train():

    print("Loading pretrained model...")
    nlp = spacy.load("en_core_web_sm")

    ner = nlp.get_pipe("ner")

    labels = ["ACTOR", "OBJECT", "CONDITION", "TIME"]
    
    for label in labels:
        ner.add_label(label)

    random.shuffle(TRAIN_DATA)

    split = int(len(TRAIN_DATA) * 0.8)
    train_data = TRAIN_DATA[:split]
    val_data = TRAIN_DATA[split:]

    optimizer = nlp.resume_training()

    print("Starting fine-tuning...\n")

    for epoch in range(35):
        random.shuffle(train_data)
        losses = {}

        for text, annotations in train_data:
            try:
                doc = nlp.make_doc(text)
                example = Example.from_dict(doc, annotations)
                nlp.update([example], sgd=optimizer, losses=losses)
            except:
                continue

        print(f"Epoch {epoch+1}/20 - Loss: {losses.get('ner',0):.4f}")

    print("\nTraining complete.\n")

    evaluate_ner(nlp, val_data)

    nlp.to_disk("ner_model")
    print("\nNER model saved successfully.")


def evaluate_ner(nlp, val_data):

    tp = 0
    fp = 0
    fn = 0

    for text, annotations in val_data:
        doc = nlp(text)

        predicted = {(ent.start_char, ent.end_char, ent.label_) for ent in doc.ents}
        actual = set(annotations["entities"])

        tp += len(predicted & actual)
        fp += len(predicted - actual)
        fn += len(actual - predicted)

    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0

    print(f"\nPrecision: {round(precision,3)}")
    print(f"Recall:    {round(recall,3)}")
    print(f"F1 Score:  {round(f1,3)}")


if __name__ == "__main__":
    train()