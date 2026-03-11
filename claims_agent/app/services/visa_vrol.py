from app.models.decision_result import DecisionResult
from app.services.reason_code_mapping import VISA_REASON_CODE_MAP

def process_visa_claim(claim: dict) -> DecisionResult:
    decision_path = []

    reason_code = claim.get("reason_code", "")
    evidence_provided = claim.get("evidence_provided", [])

    decision_path.append(f"Received claim for Visa reason code {reason_code}")

    evidence_required = VISA_REASON_CODE_MAP.get(reason_code, [])
    decision_path.append(f"Required evidence: {evidence_required}")
    decision_path.append(f"Provided evidence: {evidence_provided}")

    evidence_missing = [e for e in evidence_required if e not in evidence_provided]
    decision_path.append(f"Missing evidence: {evidence_missing}")

    evidence_complete = len(evidence_missing) == 0

    if evidence_complete:
        decision = "approved"
        decision_path.append("Evidence complete — claim approved")
    else:
        decision = "rejected"
        decision_path.append("Evidence incomplete — claim rejected")

    return DecisionResult(
        network="Visa",
        reason_code=reason_code,
        evidence_required=evidence_required,
        evidence_provided=evidence_provided,
        evidence_missing=evidence_missing,
        evidence_complete=evidence_complete,
        decision=decision,
        decision_path=decision_path
    )