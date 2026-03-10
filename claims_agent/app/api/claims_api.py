from fastapi import APIRouter
from app.agents.claims_agent import ClaimsAgent
from app.models.claim import Claim
from pydantic import BaseModel
from typing import List, Optional
from app.services.matching import find_best_match
from app.services.rules_engine import apply_reg_e_rules

router = APIRouter()
agent = ClaimsAgent()

@router.post("/process-claim")
def process_claim(claim: Claim):
    return agent.process_claim(claim)

class ClaimRequest(BaseModel):
    card_number: str
    amount: float
    date: str
    merchant: Optional[str] = None
    dispute_reason: Optional[str] = "unauthorized"
    evidence_provided: List[str] = []

@router.post("/evaluate")
def evaluate_claim(request: ClaimRequest):
    claim_dict = request.model_dump()

    # Step 1: Match transaction
    matched = find_best_match(claim_dict)

    # Step 2: Apply Reg E rules
    reg_e_result = apply_reg_e_rules(claim_dict, matched)

    return reg_e_result

from app.services.network_router import route_to_network

@router.post("/network-route")
def network_route(request: ClaimRequest):
    claim_dict = request.model_dump()
    result = route_to_network(claim_dict)
    return result