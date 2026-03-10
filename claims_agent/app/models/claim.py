from typing import List
from pydantic import BaseModel

class Claim(BaseModel):
    card_number: str
    amount: float
    date: str
    merchant: str
    dispute_reason: str
    evidence_provided: List[str] = []