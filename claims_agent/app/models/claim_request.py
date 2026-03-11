from typing import List, Optional
from pydantic import BaseModel, field_validator

class ClaimRequest(BaseModel):
    claim_id: Optional[str] = None
    card_number: str
    amount: float
    date: str
    merchant: str

    # Make network optional
    network: Optional[str] = None

    reason_code: str
    evidence_provided: List[str] = []