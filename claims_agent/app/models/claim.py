from typing import List, Optional
from pydantic import BaseModel

class Claim(BaseModel):
    claim_id: Optional[str] = None
    card_number: str
    amount: float
    date: str
    merchant: str

    # Day 17 fields
    network: Optional[str] = None       # "visa" or "mastercard"

    reason_code: str                    # e.g., "4855", "10.4"
    evidence_provided: List[str] = []   # list of evidence strings
