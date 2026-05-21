def report_agent(state):

    report = f"""
===== RAPPORT FINAL =====

Cas patient:
{state.get("patient_case")}

-------------------------
SYNTHÈSE CLINIQUE
-------------------------
{state.get("diagnostic_summary")}

-------------------------
TRAITEMENT MÉDECIN
-------------------------
{state.get("physician_treatment")}

-------------------------
NOTE
-------------------------
Ce système ne remplace pas une consultation médicale.
"""

    return {
        "final_report": report
    }