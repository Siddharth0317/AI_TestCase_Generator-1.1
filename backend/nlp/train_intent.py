import spacy
import random
import os
from spacy.training.example import Example
from data.intent_data import TRAIN_DATA


def train():

    print("Loading pretrained English model...")
    nlp = spacy.load("en_core_web_sm")

    # Remove existing textcat if present
    if "textcat" in nlp.pipe_names:
        nlp.remove_pipe("textcat")

    textcat = nlp.add_pipe("textcat", last=True)

    labels = [
        "LOGIN",
        "REGISTER",
        "SEARCH",
        "CRUD",
        "VALIDATION",
        "AUTHORIZATION"
    ]

    for label in labels:
        textcat.add_label(label)

    random.shuffle(TRAIN_DATA)

    split = int(len(TRAIN_DATA) * 0.8)
    train_data = TRAIN_DATA[:split]
    val_data = TRAIN_DATA[split:]

    print("Initializing model...")
    nlp.initialize()

    print("Starting training...\n")

    for epoch in range(25):
        random.shuffle(train_data)
        losses = {}

        for text, annotations in train_data:

            doc = nlp.make_doc(text)

            original_cats = annotations["cats"]

            # Remove PERFORMANCE
            filtered_cats = {
                k: v for k, v in original_cats.items()
                if k != "PERFORMANCE"
            }

            # Pick single label
            main_label = None
            for k, v in filtered_cats.items():
                if v == 1:
                    main_label = k
                    break

            new_cats = {label: 0 for label in labels}
            if main_label:
                new_cats[main_label] = 1

            example = Example.from_dict(doc, {"cats": new_cats})
            nlp.update([example], losses=losses)

        print(f"Epoch {epoch+1}/25 - Loss: {losses.get('textcat',0):.4f}")

    print("\nTraining complete.\n")

    evaluate(nlp, val_data, labels)

    model_path = os.path.join(os.path.dirname(__file__), "intent_model")
    nlp.to_disk(model_path)

    print("\nIntent model saved successfully.")


def evaluate(nlp, val_data, labels):

    correct = 0
    total = len(val_data)

    for text, annotations in val_data:

        doc = nlp(text)
        predicted = max(doc.cats, key=doc.cats.get)

        original_cats = annotations["cats"]

        filtered_cats = {
            k: v for k, v in original_cats.items()
            if k != "PERFORMANCE"
        }

        actual = None
        for k, v in filtered_cats.items():
            if v == 1:
                actual = k
                break

        if predicted == actual:
            correct += 1

    accuracy = correct / total if total > 0 else 0
    print(f"Validation Accuracy: {round(accuracy,3)}")


if __name__ == "__main__":
    train()