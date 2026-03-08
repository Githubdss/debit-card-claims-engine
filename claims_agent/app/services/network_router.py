from typing import Dict, Any


def determine_network(card_number: str) -> str:
    """
    Determine network based on BIN (first 6 digits).
    Visa: starts with 4
    Mastercard: starts with 5
    """
    if card_number.startswith("4"):
        return "visa"
    if card_number.startswith("5"):
        return "mastercard"
    return "unknown"


def route_to_network(claim: Dict[str, Any]) -> Dict[str, Any]:
    """
    Route claim to Visa VROL or Mastercard DRS.
    """
    network = determine_network(claim["card_number"])

    if network == "visa":
        from app.services.visa_vrol import process_visa_claim
        return {
            "network": "visa",
            "result": process_visa_claim(claim)
        }

    if network == "mastercard":
        from app.services.mastercard_drs import process_mc_claim
        return {
            "network": "mastercard",
            "result": process_mc_claim(claim)
        }

    return {
        "network": "unknown",
        "result": {"message": "Unsupported network"}
    }