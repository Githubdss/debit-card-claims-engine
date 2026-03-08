from app.services.reason_codes import map_mc_reason_code

def process_mc_claim(claim: dict) -> dict:
    """
    Mock Mastercard DRS workflow with reason code mapping.
    """
    reason_code = map_mc_reason_code(claim)

    return {
        "drs_case_id": "DRS-" + claim["card_number"][-4:],
        "status": "submitted",
        "reason_code": reason_code,
        "message": "Mastercard DRS case created successfully"
    }