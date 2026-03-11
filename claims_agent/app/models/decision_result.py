from typing import List
from pydantic import BaseModel

class DecisionResult(BaseModel):
    network: str
    reason_code: str
    evidence_required: List[str]
    evidence_provided: List[str]
    evidence_missing: List[str]
    evidence_complete: bool
    decision: str
    decision_path: List[str]