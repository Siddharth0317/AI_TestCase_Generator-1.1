from fastapi import FastAPI
from pydantic import BaseModel

from backend.nlp.intent_classifier import predict_intent
from backend.nlp.entity_extractor import extract_entities
from backend.rule_engine import enhance_entities
from backend.generator import generate_test_case
from backend.ranking import select_best
from backend.automation.selenium_runner import run_test_case
from backend.history_manager import save_execution, get_history
from backend.report_generator import generate_full_report
from fastapi.responses import FileResponse
import uuid

app = FastAPI()

class Requirement(BaseModel):
    text: str
    url: str | None = None
    
@app.post("/generate")
def generate(req: Requirement):

    intent = predict_intent(req.text)
    entities = extract_entities(req.text)

    test_case = generate_test_case(intent, entities)

    return {
        "intent": intent,
        "entities": entities,
        "test_case": test_case
    }



@app.post("/execute")
def execute(req: Requirement):

    try:
        intent = predict_intent(req.text)
        entities = extract_entities(req.text)

        test_case = generate_test_case(intent, entities)

        execution_result = run_test_case(
            test_case,
            req.url if req.url else None
        )
        save_execution(test_case, execution_result)
        return {
            "intent": intent,
            "entities": entities,
            "test_case": test_case,
            "execution_result": execution_result
        }

    except Exception as e:
        return {"error": str(e)}

@app.post("/export")
def export_report(req: Requirement):

    intent = predict_intent(req.text)
    entities = extract_entities(req.text)

    test_case = generate_test_case(intent, entities)
    execution_result = run_test_case(test_case, req.url)

    filename = f"report_{uuid.uuid4().hex}.pdf"
    generate_full_report(filename, test_case, execution_result)

    return FileResponse(filename, media_type="application/pdf", filename="Test_Report.pdf")

@app.get("/history")
def history():  
    return get_history()        