from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.transactions import filter_transactions


router = APIRouter(prefix="/transactions", tags=["Transactions"])


class TransactionLookupRequest(BaseModel):
    card_number: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None


@router.post("/lookup")
def lookup_transactions(request: TransactionLookupRequest):
    results = filter_transactions(
        card_number=request.card_number,
        start_date=request.start_date,
        end_date=request.end_date,
    )
    return {"transactions": results}

class MatchRequest(BaseModel):
    card_number: str
    amount: float
    date: str
    merchant: Optional[str] = None


@router.post("/match")
def match_transaction(request: MatchRequest):
    claim_dict = request.dict()
    from app.services.matching import find_best_match

    result = find_best_match(claim_dict)
    return result or {"message": "No good match found"}