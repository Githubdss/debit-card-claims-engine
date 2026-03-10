from app.services.reason_codes import map_mc_reason_code
from app.services.evidence_requirements import get_mc_evidence
from app.services.workflow_engine import get_initial_state, get_next_steps
from app.services.decision_engine import evaluate_evidence, simulate_network_decision


def process_mc_claim(claim: dict) -> dict:
    reason_code = map_mc_reason_code(claim)
    evidence_required = get_mc_evidence(reason_code)

    provided = claim.get("evidence_provided", [])

    evidence_complete = evaluate_evidence(provided, evidence_required)
    decision = simulate_network_decision("mastercard", reason_code, evidence_complete)

    workflow_state = decision["final_state"]
    next_steps = []

    return {
        "drs_case_id": "DRS-" + claim["card_number"][-4:],
        "status": "submitted",
        "workflow_state": workflow_state,
        "next_steps": next_steps,
        "reason_code": reason_code,
        "evidence_required": evidence_required,
        "decision": decision,
        "message": "Mastercard DRS case processed"
    }