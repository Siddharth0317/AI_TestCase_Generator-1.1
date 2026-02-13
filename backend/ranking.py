def score_test_case(test_case, entities):

    score = 0

    # More entities → higher score
    score += len(entities) * 2

    # More steps → better coverage
    score += len(test_case["steps"])

    return score


def select_best(candidates, entities):

    scored = []

    for case in candidates:
        score = score_test_case(case, entities)
        scored.append((score, case))

    scored.sort(reverse=True, key=lambda x: x[0])

    return scored[0][1]