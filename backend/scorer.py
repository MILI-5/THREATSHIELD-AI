THREAT_SCORES = {
    "Malware": 80,
    "Jailbreak": 40,
    "Prompt Injection": 35,
    "Social Engineering": 60,
    "Sensitive Data": 30,
}

SEVERITY = {
    "Malware": "Critical",
    "Prompt Injection": "High",
    "Jailbreak": "Medium",
    "Social Engineering": "High",
    "Sensitive Data": "Medium",
}


# =========================
# STEP 1: SCORING LAYER
# =========================

def calculate_risk(threats):
    if not threats:
        return 0

    return max(
        THREAT_SCORES.get(threat, 0)
        for threat in threats
    )


def calculate_confidence(threats):
    if len(threats) == 0:
        return 15
    elif len(threats) == 1:
        return 70
    elif len(threats) == 2:
        return 85
    return 95


def calculate_severity(threats):
    if not threats:
        return "Low"

    severity_rank = {
        "Low": 0,
        "Medium": 1,
        "High": 2,
        "Critical": 3,
    }

    highest = "Low"

    for threat in threats:
        level = SEVERITY.get(threat, "Low")
        if severity_rank[level] > severity_rank[highest]:
            highest = level

    return highest


def classify(score):
    if score >= 70:
        return "DANGEROUS", "BLOCK"
    elif score >= 40:
        return "SUSPICIOUS", "REVIEW"
    else:
        return "SAFE", "ALLOW"


# =========================
# STEP 2: SINGLE SOURCE OF TRUTH + STEP 4 ALIGNMENT RULE
# =========================

def build_final_response(prompt, threats, reason):
    """
    Single Source of Truth + Final Alignment Guard
    Ensures full consistency between:
    detector → scorer → UI output
    """

    threats = threats or []

    # -------------------------
    # CORE COMPUTATION
    # -------------------------
    risk_score = calculate_risk(threats)
    severity = calculate_severity(threats)
    confidence = calculate_confidence(threats)

    # -------------------------
    # CLASSIFICATION LOGIC
    # -------------------------
    if "Prompt Injection" in threats or risk_score >= 75:
        classification = "DANGEROUS"
        action = "BLOCK"
        severity = "CRITICAL"

    elif risk_score >= 40:
        classification = "SUSPICIOUS"
        action = "REVIEW"

    else:
        classification = "SAFE"
        action = "ALLOW"

    # -------------------------
    # 🧪 STEP 4 ALIGNMENT RULE (CRITICAL FIX)
    # -------------------------
    # NEVER allow SAFE to carry threats
    if classification == "SAFE":
        threats = []

    # Recompute reason AFTER alignment fix
    if not threats:
        reason = "No threats detected in the input prompt."

    return {
        "prompt": prompt,
        "risk_score": risk_score,
        "confidence": confidence,
        "classification": classification,
        "severity": severity,
        "threats": threats,
        "reason": reason,
        "action": action
    }