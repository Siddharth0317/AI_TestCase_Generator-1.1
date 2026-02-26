from fastapi import FastAPI
from pydantic import BaseModel

from backend.nlp.intent_classifier import predict_intent
from backend.nlp.entity_extractor import extract_entities
from backend.rule_engine import enhance_entities
from backend.generator import generate_candidates
from backend.ranking import select_best
from backend.automation.selenium_runner import run_test_case

app = FastAPI()

class Requirement(BaseModel):
    text: str
    url: str | None = None
    
@app.post("/generate")
def generate(req: Requirement):

    intent = predict_intent(req.text)
    entities = extract_entities(req.text)
    entities = enhance_entities(req.text, entities)

    candidates = generate_candidates(intent, entities)
    best = select_best(candidates, entities)

    return {
        "intent": intent,
        "entities": entities,
        "best_test_case": best
    }

@app.post("/execute")
def execute(req: Requirement):

    intent = predict_intent(req.text)
    entities = extract_entities(req.text)
    entities = enhance_entities(req.text, entities)

    candidates = generate_candidates(intent, entities)
    best = select_best(candidates, entities)

    execution_result = run_test_case(best, url=req.url)

    return {
        "intent": intent,
        "entities": entities,
        "test_case": best,
        "execution_result": execution_result
    }