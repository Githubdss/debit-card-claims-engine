import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.agents.claims_agent import ClaimsAgent
from app.models.claim import Claim

def test_day10_matching():
    agent = ClaimsAgent()

    claim = Claim(
        claim_id="C2001",
        card_number="412345******1234",
        dispute_date="2025-01-10",
        dispute_amount=120.50,
        merchant="ABC STORE",
        start_date="2025-01-01",
        end_date="2025-01-31",
        description="Test"
    )

    # Call the agent's internal matching logic
    transactions = [
        {
            "card_number": "412345******1234",
            "transaction_id": "TX1001",
            "date": "2025-01-10",
            "amount": 120.50,
            "merchant": "ABC STORE",
            "mcc": "5411",
            "network": "VISA",
            "status": "POSTED"
        },
        {
            "card_number": "412345******1234",
            "transaction_id": "TX1002",
            "date": "2025-01-15",
            "amount": 50.00,
            "merchant": "GROCERY MART",
            "mcc": "5411",
            "network": "VISA",
            "status": "POSTED"
        }
    ]

    matched = agent._match_transaction(claim, transactions)

    assert matched["transaction_id"] == "TX1001"