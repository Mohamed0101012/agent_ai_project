def get_question(question_index: int):

    QUESTIONS = [
        "Depuis quand avez-vous les symptômes ?",
        "Avez-vous de la fièvre ?",
        "Avez-vous une toux ?",
        "Avez-vous des difficultés respiratoires ?",
        "Avez-vous des antécédents médicaux ?"
    ]

    if 0 <= question_index < len(QUESTIONS):
        return QUESTIONS[question_index]

    return None