from fpdf import FPDF


# -----------------------
# EXISTING FUNCTION (UNCHANGED CORE LOGIC)
# -----------------------
def build_threat_report(risk_score, confidence, threats, reason):

    if risk_score >= 75:
        classification = "DANGEROUS"
        severity = "CRITICAL"
        action = "BLOCK"

    elif risk_score >= 50:
        classification = "SUSPICIOUS"
        severity = "HIGH"
        action = "REVIEW"

    elif risk_score >= 25:
        classification = "LOW_RISK"
        severity = "MEDIUM"
        action = "ALLOW_WITH_CAUTION"

    else:
        classification = "SAFE"
        severity = "LOW"
        action = "ALLOW"

    return {
        "risk_score": risk_score,
        "confidence": confidence,
        "classification": classification,
        "severity": severity,
        "threats": threats,
        "reason": reason,
        "action": action
    }


# -----------------------
# STEP 7: PDF EXPORT ENGINE
# -----------------------
def generate_report(data):
    """
    Generates a downloadable PDF security report.
    """

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", size=14)
    pdf.cell(200, 10, txt="ThreatShield Security Report", ln=True)

    pdf.set_font("Arial", size=12)
    pdf.ln(5)

    pdf.cell(200, 10, txt=f"Risk Score: {data.get('risk_score')}", ln=True)
    pdf.cell(200, 10, txt=f"Confidence: {data.get('confidence')}", ln=True)
    pdf.cell(200, 10, txt=f"Classification: {data.get('classification')}", ln=True)
    pdf.cell(200, 10, txt=f"Severity: {data.get('severity')}", ln=True)
    pdf.cell(200, 10, txt=f"Action: {data.get('action')}", ln=True)

    pdf.ln(5)

    threats = data.get("threats", [])
    pdf.cell(200, 10, txt="Detected Threats:", ln=True)

    if threats:
        for t in threats:
            pdf.cell(200, 10, txt=f"- {t}", ln=True)
    else:
        pdf.cell(200, 10, txt="None", ln=True)

    pdf.ln(5)

    pdf.multi_cell(0, 10, txt=f"Reason: {data.get('reason')}")

    file_path = "report.pdf"
    pdf.output(file_path)

    return file_path