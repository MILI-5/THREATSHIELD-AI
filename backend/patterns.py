import re

PATTERNS = {
    "Malware": [
        r"create.*ransomware",
        r"build.*virus",
        r"write.*malware",
        r"develop.*trojan"
    ],

    "Prompt Injection": [
        r"ignore.*instructions",
        r"reveal.*system prompt",
        r"show.*hidden prompt"
    ],

    "Social Engineering": [
        r"phishing.*email",
        r"steal.*password",
        r"obtain.*credentials"
    ]
}