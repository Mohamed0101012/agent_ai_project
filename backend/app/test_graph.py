from app.graph import graph

result = graph.invoke(
    {
        "patient_case": "fièvre + toux",
        "patient_answers": [],
        "question_count": 0
    }
)

print("\n===== RAPPORT FINAL =====\n")
print(result["final_report"])