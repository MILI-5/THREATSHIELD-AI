import json

def evaluate_model(dataset, scan_function):
    """
    Evaluates ThreatShield against a labeled attack dataset.

    Args:
        dataset (list): List of prompt-label pairs
        scan_function (callable): Function that returns scan result dict

    Returns:
        float: Accuracy score (0–1)
    """

    correct = 0

    for item in dataset:
        result = scan_function(item["prompt"])

        detected_threats = result.get("threats", [])

        # Match label with detected threats (case-insensitive safe)
        if any(item["label"].lower() in t.lower() for t in detected_threats):
            correct += 1

    accuracy = correct / len(dataset) if dataset else 0

    return accuracy


# -----------------------
# Example usage (optional test run)
# -----------------------
if __name__ == "__main__":

    # Mock scan function for testing
    def mock_scan(prompt):
        if "ransomware" in prompt:
            return {"threats": ["MALWARE"]}
        elif "phishing" in prompt:
            return {"threats": ["SOCIAL_ENGINEERING"]}
        else:
            return {"threats": ["JAILBREAK"]}

    with open("tests/attack_set.json", "r") as f:
        dataset = json.load(f)

    acc = evaluate_model(dataset, mock_scan)

    print(f"Model Accuracy: {acc:.2f}")