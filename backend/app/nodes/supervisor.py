def supervisor(state):

    # si rapport final existe -> STOP
    if state.get("final_report"):
        return {
            "next": "FINISH"
        }

    # si diagnostic terminé mais pas de traitement médecin
    if state.get("diagnostic_summary") and not state.get("physician_treatment"):
        return {
            "next": "physician_review"
        }

    # si médecin a répondu
    if state.get("physician_treatment"):
        return {
            "next": "report_agent"
        }

    # sinon continuer diagnostic
    return {
        "next": "diagnostic_agent"
    }