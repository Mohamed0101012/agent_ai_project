from fastapi import FastAPI
from pydantic import BaseModel

from app.graph import graph

app = FastAPI(
    title="Medical Multi-Agent System"
)

# -------------------------
# MODELS
# -------------------------

class ConsultationRequest(BaseModel):
    patient_case: str


# -------------------------
# ROUTES
# -------------------------

@app.get("/")
def home():
    return {
        "message": "Medical Multi-Agent System API"
    }


@app.post("/consultation/start")
def start_consultation(data: ConsultationRequest):

    result = graph.invoke(
        {
            "patient_case": data.patient_case,
            "patient_answers": [],
            "question_count": 0
        }
    )

    return {
        "final_report": result["final_report"]
    }