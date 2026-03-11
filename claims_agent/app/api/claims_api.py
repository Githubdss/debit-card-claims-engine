from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Optional
from app.agents.claims_agent import ClaimsAgent
from app.models.claim import Claim
from app.models.claim_request import ClaimRequest
from app.models.decision_result import DecisionResult
from app.services.matching import find_best_match
from app.services.rules_engine import apply_reg_e_rules
from app.services.decision_engine import process_claim

router = APIRouter()
agent = ClaimsAgent()

@router.post("/process-claim")
def process_claim(claim: Claim):
    return agent.process_claim(claim)

class ClaimRequest(BaseModel):
    claim_id: str
    card_number: str
    amount: float
    date: str
    merchant: str
    dispute_reason: Optional[str] = "unauthorized"
    network: str
    reason_code: str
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

from fastapi import APIRouter
from app.models.claim_request import ClaimRequest
from app.models.decision_result import DecisionResult
from app.services.decision_engine import process_claim

router = APIRouter()

@router.post("/network-route", response_model=DecisionResult)
def network_route(request: ClaimRequest):
    claim_dict = request.model_dump()
    result = process_claim(claim_dict)
    return result
