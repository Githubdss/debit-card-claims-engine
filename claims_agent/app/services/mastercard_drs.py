from app.services.reason_codes import map_mc_reason_code
from app.services.evidence_requirements import get_mc_evidence
from app.services.workflow_engine import get_initial_state, get_next_steps


def process_mc_claim(claim: dict) -> dict:
    reason_code = map_mc_reason_code(claim)
    evidence_required = get_mc_evidence(reason_code)

    workflow_state = get_initial_state("mastercard")
    next_steps = get_next_steps("mastercard", reason_code)

    return {
        "drs_case_id": "DRS-" + claim["card_number"][-4:],
        "status": "submitted",
        "workflow_state": workflow_state,
        "next_steps": next_steps,
        "reason_code": reason_code,
        "evidence_required": evidence_required,
        "message": "Mastercard DRS case created successfully"
    }