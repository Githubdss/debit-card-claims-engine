from typing import Dict, Any


def map_visa_reason_code(claim: Dict[str, Any]) -> str:
    """
    Map claim to a Visa reason code (simplified but realistic).
    """
    reason = (claim.get("dispute_reason") or "").lower()
    channel = (claim.get("channel") or "").lower()

    # Fraud / Unauthorized
    if "unauthorized" in reason or "fraud" in reason:
        return "10.4"  # Other Fraud – Card-Absent Environment

    # Merchandise / Services Not Received
    if "not received" in reason:
        return "13.1"

    # Cancelled Recurring
    if "cancel" in reason and "recurring" in reason:
        return "13.2"

    # Not as Described / Quality
    if "quality" in reason or "services" in reason:
        return "13.3"

    # Recurring transaction issues
    if channel == "recurring":
        return "13.2"

    # Default fallback
    return "10.4"
    


def map_mc_reason_code(claim: Dict[str, Any]) -> str:
    """
    Map claim to a Mastercard reason code (simplified but realistic).
    """
    reason = (claim.get("dispute_reason") or "").lower()
    channel = (claim.get("channel") or "").lower()

    # Fraud / Unauthorized
    if "unauthorized" in reason or "fraud" in reason:
        return "4837"  # No Cardholder Authorization

    # Goods/Services Not Provided
    if "not received" in reason:
        return "4855"

    # Cancelled Recurring
    if "cancel" in reason and "recurring" in reason:
        return "4841"

    # Quality / Not as Described
    if "quality" in reason or "services" in reason:
        return "4853"

    # Recurring issues
    if channel == "recurring":
        return "4841"

    # Default fallback
    return "4837"