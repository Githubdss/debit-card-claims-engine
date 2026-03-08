from app.services.reason_codes import map_visa_reason_code

def process_visa_claim(claim: dict) -> dict:
    """
    Mock Visa VROL workflow with reason code mapping.
    """
    reason_code = map_visa_reason_code(claim)

    return {
        "vrol_case_id": "VROL-" + claim["card_number"][-4:],
        "status": "submitted",
        "reason_code": reason_code,
        "message": "Visa VROL case created successfully"
    }