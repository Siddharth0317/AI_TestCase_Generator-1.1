from automation.selenium_runner import run_test_case

@app.post("/execute")
def execute(req: Requirement):

    intent = predict_intent(req.text)
    entities = extract_entities(req.text)
    entities = enhance_entities(req.text, entities)

    candidates = generate_candidates(intent, entities)
    best_case = select_best(candidates, entities)

    execution_result = run_test_case(best_case)

    return {
        "test_case": best_case,
        "execution_result": execution_result
    }