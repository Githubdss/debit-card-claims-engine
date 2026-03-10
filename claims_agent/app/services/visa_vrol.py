from app.services.reason_codes import map_visa_reason_code
from app.services.evidence_requirements import get_visa_evidence
from app.services.workflow_engine import get_initial_state, get_next_steps
from app.services.decision_engine import evaluate_evidence, simulate_network_decision


def process_visa_claim(claim: dict) -> dict:
    reason_code = map_visa_reason_code(claim)
    evidence_required = get_visa_evidence(reason_code)

    # Provided evidence (optional for now)
    provided = claim.get("evidence_provided", [])

    evidence_complete = evaluate_evidence(provided, evidence_required)
    decision = simulate_network_decision("visa", reason_code, evidence_complete)

    workflow_state = decision["final_state"]
    next_steps = []

    return {
        "vrol_case_id": "VROL-" + claim["card_number"][-4:],
        "status": "submitted",
        "workflow_state": workflow_state,
        "next_steps": next_steps,
        "reason_code": reason_code,
        "evidence_required": evidence_required,
        "decision": decision,
        "message": "Visa VROL case processed"
    }