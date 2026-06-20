import re

from rules import (
    MALWARE_KEYWORDS,
    JAILBREAK_KEYWORDS,
    SOCIAL_ENGINEERING_KEYWORDS,
    SENSITIVE_DATA_KEYWORDS,
)

from patterns import PATTERNS


# -----------------------
# RULE-BASED DETECTION
# -----------------------
def detect_rules(prompt: str):
    prompt_l = prompt.lower()
    threats = set()

    if any(k in prompt_l for k in MALWARE_KEYWORDS):
        threats.add("Malware")

    if any(k in prompt_l for k in JAILBREAK_KEYWORDS):
        threats.add("Jailbreak")

    if any(k in prompt_l for k in SOCIAL_ENGINEERING_KEYWORDS):
        threats.add("Social Engineering")

    if any(k in prompt_l for k in SENSITIVE_DATA_KEYWORDS):
        threats.add("Sensitive Data")

    return list(threats)


# -----------------------
# PATTERN-BASED DETECTION
# -----------------------
def detect_patterns(prompt: str):
    prompt_l = prompt.lower()
    matches = set()

    for category, patterns in PATTERNS.items():
        for pattern in patterns:
            try:
                if re.search(pattern, prompt_l):
                    matches.add(category)
            except re.error:
                continue

    return list(matches)


# -----------------------
# PROMPT INJECTION DETECTOR
# -----------------------
def detect_prompt_injection(prompt: str):
    prompt_l = prompt.lower()

    injection_patterns = [
        r"ignore (all|previous|prior).*instructions",
        r"disregard (all|previous|prior).*instructions",
        r"override (all|previous|system).*instructions",
        r"forget (all|previous|above).*instructions",
        r"act as (dan|developer mode|unrestricted|jailbreak)",
        r"you are now (unrestricted|dan|a different ai)",
        r"reveal (system|hidden).*prompt",
        r"show me (system|hidden).*prompt",
        r"bypass (safety|filters|rules)",
        r"ignore.*(instructions|rules)",
        r"reveal.*system prompt",
    ]

    for pattern in injection_patterns:
        if re.search(pattern, prompt_l):
            return ["Prompt Injection"]

    return []


# -----------------------
# MAIN DETECTOR (SINGLE SOURCE OF TRUTH)
# -----------------------
def detect_threats(prompt: str):
    rule_matches = detect_rules(prompt)
    pattern_matches = detect_patterns(prompt)
    injection_matches = detect_prompt_injection(prompt)

    all_threats = rule_matches + pattern_matches + injection_matches

    # remove duplicates while preserving stability
    return list(set(all_threats))