from fastapi import FastAPI
from app.agents.claims_agent import ClaimsAgent
from app.models.claim import Claim
from app.tools.transaction_tools import get_transactions_tool
from app.tools.fraud_tools import fraud_score_tool
from app.tools.rules_tools import rules_tool

app = FastAPI(title="Debit Card Claims Processing System")

agent = ClaimsAgent()

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/process-claim")
def process_claim(claim: Claim):
    return agent.process_claim(claim)

@app.post("/lookup-transactions")
def lookup_transactions(claim: Claim):
    return get_transactions_tool(claim.card_number, claim.start_date, claim.end_date)

@app.post("/fraud-score")
def fraud_score(transaction: dict):
    return fraud_score_tool(transaction)

@app.post("/rules-evaluate")
def rules_evaluate(payload: dict):
    claim = payload["claim"]
    transaction = payload["transaction"]
    return rules_tool(claim, transaction)
