from app.tools.patient_tools import get_question
from app.llm import llm

def diagnostic_agent(state):

    count = state.get("question_count", 0)
    answers = state.get("patient_answers", [])

    # poser les 5 questions
    if count < 5:

        question = get_question(count)

        return {
            "current_question": question,
            "patient_answers": answers + [f"Réponse patient {count+1}"],
            "question_count": count + 1
        }

    # génération IA
    prompt = f"""
    Tu es un assistant médical académique.

    Cas patient :
    {state.get("patient_case")}

    Réponses patient :
    {answers}

    Génère :
    - une synthèse clinique préliminaire
    - une recommandation intermédiaire prudente

    IMPORTANT :
    ne jamais donner de diagnostic définitif.
    """

    response = llm.invoke(prompt)

    return {
        "diagnostic_summary": response.content
    }