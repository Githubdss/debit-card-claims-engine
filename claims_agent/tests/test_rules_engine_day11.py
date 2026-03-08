import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.rules_engine import evaluate_claim_rules
from app.models.claim import Claim


def test_rules_engine_day11_pass():
    claim = Claim(
        claim_id="C3001",
        card_number="412345******1234",
        dispute_date="2025-03-10",
        dispute_amount=120.50,
        merchant="ABC STORE",
        start_date="2025-01-01",
        end_date="2025-03-31",
        description="Test"
    )

    transaction = {
        "card_number": "412345******1234",
        "transaction_id": "TX1001",
        "date": "2025-02-10",
        "amount": 120.50,
        "merchant": "ABC STORE",
        "mcc": "5411",
        "network": "VISA",
        "status": "POSTED"
    }

    result = evaluate_claim_rules(claim, transaction)
    assert result["rules_passed"] is True
    assert len(result["failed_rules"]) == 0


def test_rules_engine_day11_fail_60_day():
    claim = Claim(
        claim_id="C3002",
        card_number="412345******1234",
        dispute_date="2025-06-10",
        dispute_amount=120.50,
        merchant="ABC STORE",
        start_date="2025-01-01",
        end_date="2025-06-30",
        description="Late dispute"
    )

    transaction = {
        "card_number": "412345******1234",
        "transaction_id": "TX1001",
        "date": "2025-02-10",
        "amount": 120.50,
        "merchant": "ABC STORE",
        "mcc": "5411",
        "network": "VISA",
        "status": "POSTED"
    }

    result = evaluate_claim_rules(claim, transaction)
    assert result["rules_passed"] is False
    assert any(r["rule"] == "60_DAY_WINDOW" and r["passed"] is False for r in result["rules"])