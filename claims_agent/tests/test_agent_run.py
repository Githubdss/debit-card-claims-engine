import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.agents.claims_agent import ClaimsAgent
from app.agents.claims_agent import ClaimsAgent
from app.models.claim import Claim

agent = ClaimsAgent()

claim = Claim(
    claim_id="C1001",
    card_number="412345******1234",
    dispute_date="2025-01-12",
    dispute_amount=120.50,
    merchant="ABC STORE",
    start_date="2025-01-01",
    end_date="2025-01-31",
    description="Unauthorized transaction"
)

result = agent.process_claim(claim)
print(result)