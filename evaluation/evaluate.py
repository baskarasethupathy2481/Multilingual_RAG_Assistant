import json


def keyword_score(answer, expected_keywords):

    answer_lower = answer.lower()

    matched = 0

    for keyword in expected_keywords:

        if keyword.lower() in answer_lower:
            matched += 1

    return matched / len(expected_keywords)


def load_questions():

    with open(
        "evaluation/questions.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)