def analyze_prompt(prompt: str, threats: list):
    
    # 1. Single scoring system (clean + explainable)
    WEIGHTS = {
        "Malware": 90,
        "Prompt Injection": 85,
        "Jailbreak": 80,
        "Social Engineering": 75,
        "Sensitive Data": 65
    }

    # 2. Compute score
    score = 0
    for t in threats:
        score += WEIGHTS.get(t, 0)

    score = min(score, 100)

    # 3. Classification (ONLY derived from score)
    if score <= 30:
        classification = "SAFE"
        action = "ALLOW"

    elif score <= 70:
        classification = "SUSPICIOUS"
        action = "REVIEW"

    else:
        classification = "DANGEROUS"
        action = "BLOCK"

    # 4. Reason (consistent + explainable)
    if threats:
        reason = f"Detected threat vectors: {', '.join(threats)}"
    else:
        reason = "No malicious intent detected"

    return {
        "risk_score": score,
        "classification": classification,
        "action": action,
        "threats": threats,
        "reason": reason
    }