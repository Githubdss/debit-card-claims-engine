def process_mc_claim(claim: dict) -> dict:
    """
    Mock Mastercard DRS workflow.
    """
    return {
        "drs_case_id": "DRS-" + claim["card_number"][-4:],
        "status": "submitted",
        "message": "Mastercard DRS case created successfully"
    }