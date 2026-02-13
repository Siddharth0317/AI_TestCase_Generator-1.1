def generate_candidates(intent, entities):

    actor = entities.get("ACTOR", "User")
    action = entities.get("ACTION", "perform action")

    candidates = []

    # Template 1
    candidates.append({
        "title": f"Verify {intent} functionality",
        "steps": [
            f"Open application",
            f"{actor} performs {action}"
        ],
        "expected": "System behaves correctly"
    })

    # Template 2
    candidates.append({
        "title": f"Check {intent} scenario",
        "steps": [
            f"Navigate to relevant page",
            f"Execute {action}",
            "Validate response"
        ],
        "expected": "Expected outcome observed"
    })

    # Template 3
    candidates.append({
        "title": f"Validate {intent} edge case",
        "steps": [
            f"Provide test input",
            f"Trigger {action}",
            "Observe behavior"
        ],
        "expected": "Correct validation message"
    })

    return candidates