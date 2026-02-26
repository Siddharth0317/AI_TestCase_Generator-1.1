def generate_candidates(intent, entities):

    actor = entities.get("ACTOR", "User")
    action = entities.get("ACTION", "perform action")

    candidates = []

    candidates.append({
        "title": f"Verify {intent} functionality",
        "steps": [
            f"Open application",
            f"{actor} performs {action}",
            "Validate response"
        ],
        "expected": "System behaves correctly"
    })

    candidates.append({
        "title": f"Validate {intent} edge case",
        "steps": [
            "Provide test input",
            f"Trigger {action}",
            "Observe behavior"
        ],
        "expected": "Correct validation message"
    })

    return candidates