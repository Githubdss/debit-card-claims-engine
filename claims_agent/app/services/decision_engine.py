from typing import List


def evaluate_evidence(provided: List[str], required: List[str]) -> bool:
    """
    Returns True if all required evidence items are present in the provided list.
    Matching is case-insensitive but requires exact wording.
    """
    provided_lower = [p.lower() for p in provided]

    for item in required:
        if item.lower() not in provided_lower:
            return False

    return True


def simulate_network_decision(network: str, reason_code: str, evidence_complete: bool) -> dict:
    """
    Simulates a basic network decision for Visa and Mastercard.
    """
    # Missing evidence → automatic rejection
    if not evidence_complete:
        return {
            "decision": "rejected",
            "reason": "Missing required evidence",
            "final_state": "closed"
        }

    # Visa fraud (10.x) → liability shift → auto-approve
    if network == "visa" and reason_code.startswith("10"):
        return {
            "decision": "approved",
            "reason": "Fraud liability shift",
            "final_state": "closed"
        }

    # Mastercard fraud (4837) → auto-approve
    if network == "mastercard" and reason_code == "4837":
        return {
            "decision": "approved",
            "reason": "No cardholder authorization",
            "final_state": "closed"
        }

    # All other cases → approve if evidence is complete
    return {
        "decision": "approved",
        "reason": "Sufficient documentation",
        "final_state": "closed"
    }