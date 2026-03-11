from app.models.decision_result import DecisionResult
from app.services.reason_code_mapping import MASTERCARD_REASON_CODE_MAP

def process_mc_claim(claim: dict) -> DecisionResult:
    decision_path = []

    reason_code = claim.get("reason_code", "")
    evidence_provided = claim.get("evidence_provided", [])

    decision_path.append(f"Received claim for Mastercard reason code {reason_code}")

    # Required evidence
    evidence_required = MASTERCARD_REASON_CODE_MAP.get(reason_code, [])
    decision_path.append(f"Required evidence: {evidence_required}")
    decision_path.append(f"Provided evidence: {evidence_provided}")

    # Missing evidence
    evidence_missing = [e for e in evidence_required if e not in evidence_provided]
    decision_path.append(f"Missing evidence: {evidence_missing}")

    # 1. Reject if reason code is missing
    if not reason_code:
        decision_path.append("Missing reason code — claim rejected")
        return DecisionResult(
            network="Mastercard",
            reason_code=reason_code,
            evidence_required=[],
            evidence_provided=evidence_provided,
            evidence_missing=[],
            evidence_complete=False,
            decision="rejected",
            decision_path=decision_path
        )

    # 2. Reject if reason code is unknown
    if reason_code not in MASTERCARD_REASON_CODE_MAP:
        decision_path.append(f"Unknown reason code {reason_code} — claim rejected")
        return DecisionResult(
            network="Mastercard",
            reason_code=reason_code,
            evidence_required=[],
            evidence_provided=evidence_provided,
            evidence_missing=[],
            evidence_complete=False,
            decision="rejected",
            decision_path=decision_path
        )
    
    # Evidence is only complete if:
    # - required evidence exists
    # - AND all required evidence is provided
    evidence_complete = (
        len(evidence_required) > 0 and
        len(evidence_missing) == 0
    )
    
    if evidence_complete:
        decision = "approved"
        decision_path.append("Evidence complete — claim approved")
    else:
        decision = "rejected"
        decision_path.append("Evidence incomplete — claim rejected")

    return DecisionResult(
        network="Mastercard",
        reason_code=reason_code,
        evidence_required=evidence_required,
        evidence_provided=evidence_provided,
        evidence_missing=evidence_missing,
        evidence_complete=evidence_complete,
        decision=decision,
        decision_path=decision_path
    )