from pydantic import BaseModel
from typing import Optional

class Claim(BaseModel):
    claim_id: str
    card_number: str
    dispute_date: str
    dispute_amount: float
    merchant: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    description: Optional[str] = None
