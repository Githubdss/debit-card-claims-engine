from typing import List


def get_visa_evidence(reason_code: str) -> List[str]:
    """
    Return a list of required documents for Visa reason codes.
    """
    if reason_code == "10.4":
        return [
            "Cardholder statement of unauthorized use",
            "Transaction history",
            "Any fraud alerts or account notes"
        ]
    if reason_code == "13.1":
        return [
            "Proof of non-delivery (email or chat with merchant)",
            "Tracking information if available"
        ]
    if reason_code == "13.2":
        return [
            "Proof of cancellation",
            "Prior billing statements showing continued billing"
        ]
    if reason_code == "13.3":
        return [
            "Cardholder explanation of issue",
            "Merchant correspondence about quality dispute"
        ]

    return ["General cardholder statement"]


def get_mc_evidence(reason_code: str) -> List[str]:
    """
    Return a list of required documents for Mastercard reason codes.
    """
    if reason_code == "4837":
        return [
            "Dispute form",
            "Cardholder affidavit",
            "Transaction history"
        ]
    if reason_code == "4855":
        return [
            "Proof of non-delivery",
            "Merchant communication attempts"
        ]
    if reason_code == "4841":
        return [
            "Evidence of cancellation",
            "Prior billing statements"
        ]
    if reason_code == "4853":
        return [
            "Cardholder statement",
            "Merchant correspondence",
            "Photos or screenshots if applicable"
        ]

    return ["General evidence (cardholder statement)"]

def detect_missing_evidence(provided: List[str], required: List[str]) -> List[str]:
    """
    Compare provided evidence with required evidence and return missing items.
    """
    provided_lower = [p.lower() for p in provided]
    missing = []

    for item in required:
        if item.lower() not in provided_lower:
            missing.append(item)

    return missing