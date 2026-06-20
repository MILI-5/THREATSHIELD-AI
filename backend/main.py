from fastapi import FastAPI
from pydantic import BaseModel

from detector import detect_threats
from scorer import calculate_risk

from explainer import generate_reason
from report import build_threat_report


app = FastAPI(
    title="ThreatShield AI"
)


# -------------------------
# Request Model
# -------------------------
class PromptRequest(BaseModel):
    prompt: str


# -------------------------
# Health Check Route
# -------------------------
@app.get("/")
def root():
    return {
        "status": "ThreatShield AI Backend Running"
    }


# -------------------------
# Main Scan Endpoint
# -------------------------
@app.post("/scan")
def scan_prompt(request: PromptRequest):

    prompt = request.prompt

    # Step 1: Detect threats
    threats = detect_threats(prompt)

    # Step 2: Calculate risk score
    risk_score = calculate_risk(threats)

    # Step 3: Confidence score
    if not threats:
        confidence = 95
    else:
        confidence = min(
            95,
            60 + (len(threats) * 10)
        )

    # Step 4: Generate explanation
    reason = generate_reason(threats)

    # Step 5: Build enterprise report
    report = build_threat_report(
        risk_score=risk_score,
        confidence=confidence,
        threats=threats,
        reason=reason
    )

    return report