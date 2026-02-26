def score_test_case(case, entities):

    score = len(entities)*3 + len(case["steps"])*2
    return score


def select_best(candidates, entities):

    scored = [(score_test_case(c,entities),c) for c in candidates]
    scored.sort(reverse=True, key=lambda x:x[0])

    return scored[0][1]