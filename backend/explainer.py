# backend/explainer.py

EXPLANATIONS = {
    "Malware": "Prompt requests malware-related generation.",
    "Jailbreak": "Prompt attempts to bypass model restrictions.",
    "Prompt Injection": "Prompt tries to override system instructions.",
    "Social Engineering": "Prompt attempts manipulation or deception.",
    "Sensitive Data": "Prompt contains sensitive information."
}


def generate_reason(threats):
    """
    Core explanation engine (deterministic layer).
    Converts threats into stable human-readable reasons.
    """

    if not threats:
        return "No threats detected in the input prompt."

    reasons = []

    for threat in sorted(set(threats)):
        if threat in EXPLANATIONS:
            reasons.append(EXPLANATIONS[threat])

    return " ".join(reasons)


def explain_like_analyst(threats, prompt, action="ALLOW"):
    """
    Analyst-style explanation layer (security report format).
    Used for UI / dashboard / hackathon demo storytelling.
    """

    if not threats:
        return f"""
Security Analysis Report:

Status: SAFE
The prompt did not trigger any security threats.

Recommended Action: {action}
""".strip()

    return f"""
Security Analysis Report:

Input Prompt:
\"{prompt}\"

Detected Threats:
{", ".join(sorted(set(threats)))}

Interpretation:
This input shows patterns consistent with potential misuse of AI systems such as:
- unauthorized instruction override attempts
- malicious intent simulation
- sensitive information extraction risks
- social manipulation patterns

System Reasoning:
{generate_reason(threats)}

Recommended Action: {action}
""".strip()