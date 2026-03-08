import os

# Root of your project
ROOT = "claims-agent"

# Mapping of file paths to their content
FILES = {
    "app/main.py": """from fastapi import FastAPI

app = FastAPI(title="Debit Card Claims Processing System")

@app.get("/")
def root():
    return {"status": "running", "message": "Claims system initialized"}
""",

    "app/models/claim.py": """from pydantic import BaseModel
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
""",

    "app/models/transaction.py": """from pydantic import BaseModel

class Transaction(BaseModel):
    transaction_id: str
    date: str
    amount: float
    merchant: str
    mcc: str
    network: str
    status: str
""",

    "app/models/customer.py": """from pydantic import BaseModel

class Customer(BaseModel):
    customer_id: str
    name: str
    card_number: str
""",

    "app/models/evidence.py": """from pydantic import BaseModel

class Evidence(BaseModel):
    evidence_id: str
    claim_id: str
    description: str
    file_path: str
""",

    "app/services/core_api_mock.py": """MOCK_TRANSACTIONS = [
    {
        "card_number": "412345******1234",
        "transaction_id": "TX1001",
        "date": "2025-01-10",
        "amount": 120.50,
        "merchant": "ABC STORE",
        "mcc": "5411",
        "network": "VISA",
        "status": "POSTED"
    }
]

def list_transactions(card_number: str, start_date: str, end_date: str):
    return [tx for tx in MOCK_TRANSACTIONS if tx["card_number"] == card_number]
""",

    "app/services/fraud_api_mock.py": """def get_fraud_score(transaction):
    return {"score": 0.1, "risk": "LOW"}
""",

    "app/services/rules_engine.py": """def evaluate_claim_rules(claim, transaction):
    return {"rules_passed": True, "flags": []}
""",

    "app/services/rag_engine.py": """def retrieve_policy_sections(query: str):
    return ["Policy section placeholder"]
""",

    "app/services/audit_log.py": """def log_event(event_type: str, data: dict):
    print(f"[AUDIT] {event_type}: {data}")
""",

    "app/tools/transaction_tools.py": """from app.services.core_api_mock import list_transactions

def get_transactions_tool(card_number: str, start_date: str, end_date: str):
    return list_transactions(card_number, start_date, end_date)
""",

    "app/tools/fraud_tools.py": """from app.services.fraud_api_mock import get_fraud_score

def fraud_score_tool(transaction):
    return get_fraud_score(transaction)
""",

    "app/tools/rules_tools.py": """from app.services.rules_engine import evaluate_claim_rules

def rules_tool(claim, transaction):
    return evaluate_claim_rules(claim, transaction)
""",

    "app/agents/claims_agent.py": """from app.tools.transaction_tools import get_transactions_tool
from app.tools.rules_tools import rules_tool
from app.tools.fraud_tools import fraud_score_tool
from app.network.router import detect_network
from app.services.audit_log import log_event

class ClaimsAgent:

    def __init__(self):
        pass

    def process_claim(self, claim):
        log_event("CLAIM_RECEIVED", claim.dict())

        transactions = get_transactions_tool(
            claim.card_number,
            claim.start_date,
            claim.end_date
        )
        log_event("TRANSACTIONS_RETRIEVED", {"count": len(transactions)})

        if not transactions:
            return {"status": "error", "message": "No transactions found"}

        matched_tx = self._match_transaction(claim, transactions)
        if not matched_tx:
            return {"status": "error", "message": "No matching transaction found"}

        log_event("MATCHED_TRANSACTION", matched_tx)

        rules_result = rules_tool(claim, matched_tx)
        log_event("RULES_EVALUATED", rules_result)

        fraud_result = fraud_score_tool(matched_tx)
        log_event("FRAUD_EVALUATED", fraud_result)

        decision = self._make_decision(rules_result, fraud_result)
        log_event("DECISION_MADE", decision)

        network = detect_network(claim.card_number)
        log_event("NETWORK_DETECTED", {"network": network})

        return {
            "status": "success",
            "network": network,
            "matched_transaction": matched_tx,
            "rules_result": rules_result,
            "fraud_result": fraud_result,
            "decision": decision
        }

    def _match_transaction(self, claim, transactions):
        for tx in transactions:
            if abs(tx["amount"] - claim.dispute_amount) < 0.01:
                return tx
        return None

    def _make_decision(self, rules_result, fraud_result):
        if not rules_result["rules_passed"]:
            return {"provisional_credit": False, "reason": "Rules failed"}

        if fraud_result["risk"] == "HIGH":
            return {"provisional_credit": False, "reason": "High fraud risk"}

        return {"provisional_credit": True, "reason": "Low risk"}
""",

    "app/workflows/transaction_validation.py": """def validate_transaction(claim, transactions):
    return None
""",

    "app/workflows/fraud_evaluation.py": """def evaluate_fraud(transaction):
    return None
""",

    "app/workflows/provisional_credit.py": """def determine_provisional_credit(risk_level):
    return None
""",

    "app/workflows/visa_vrol.py": """def create_vrol_case(claim, transaction):
    return None
""",

    "app/workflows/mc_drs.py": """def create_drs_case(claim, transaction):
    return None
""",

    "app/workflows/claims_pipeline.py": """def run_claims_pipeline(claim):
    return {"status": "pipeline_not_implemented"}
""",

    "app/network/router.py": """def detect_network(card_number: str) -> str:
    if card_number.startswith("4"):
        return "VISA"
    if card_number[0] in ("5", "2"):
        return "MASTERCARD"
    return "UNKNOWN"
""",

    "ui/examiner_app.py": """# Placeholder for Day 22 Streamlit UI
""",

    "tests/test_rules_engine.py": """def test_rules_engine_placeholder():
    assert True
""",

    "tests/test_transaction_lookup.py": """def test_transaction_lookup_placeholder():
    assert True
""",

    "tests/test_network_router.py": """from app.network.router import detect_network

def test_network_router():
    assert detect_network("4123") == "VISA"
    assert detect_network("5123") == "MASTERCARD"
""",

    "requirements.txt": """fastapi
uvicorn
pydantic
"""
}

# Write files
for path, content in FILES.items():
    full_path = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("All files populated successfully!")