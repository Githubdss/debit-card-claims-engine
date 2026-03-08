def process_visa_claim(claim: dict) -> dict:
    """
    Mock Visa VROL workflow.
    """
    return {
        "vrol_case_id": "VROL-" + claim["card_number"][-4:],
        "status": "submitted",
        "message": "Visa VROL case created successfully"
    }