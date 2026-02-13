def enhance_entities(text, entities):

    text_lower = text.lower()

    if "invalid" in text_lower:
        entities["CONDITION"] = "invalid data"

    if "within" in text_lower and "seconds" in text_lower:
        entities["TYPE"] = "PERFORMANCE"

    if "cannot access" in text_lower:
        entities["EXPECTED"] = "Access denied"

    return entities