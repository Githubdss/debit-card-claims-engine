from app.services.reason_codes import map_mc_reason_code
from app.services.evidence_requirements import get_mc_evidence


def process_mc_claim(claim: dict) -> dict:
    reason_code = map_mc_reason_code(claim)
    evidence_required = get_mc_evidence(reason_code)

    return {
        "drs_case_id": "DRS-" + claim["card_number"][-4:],
        "status": "submitted",
        "reason_code": reason_code,
        "evidence_required": evidence_required,
        "message": "Mastercard DRS case created successfully"
    }