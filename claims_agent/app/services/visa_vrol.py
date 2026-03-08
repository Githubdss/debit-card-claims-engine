from app.services.reason_codes import map_visa_reason_code
from app.services.evidence_requirements import get_visa_evidence
from app.services.workflow_engine import get_initial_state, get_next_steps


def process_visa_claim(claim: dict) -> dict:
    reason_code = map_visa_reason_code(claim)
    evidence_required = get_visa_evidence(reason_code)

    workflow_state = get_initial_state("visa")
    next_steps = get_next_steps("visa", reason_code)

    return {
        "vrol_case_id": "VROL-" + claim["card_number"][-4:],
        "status": "submitted",
        "workflow_state": workflow_state,
        "next_steps": next_steps,
        "reason_code": reason_code,
        "evidence_required": evidence_required,
        "message": "Visa VROL case created successfully"
    }