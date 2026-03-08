from datetime import datetime
from typing import Dict, Any, List, Optional
from app.services.transactions import filter_transactions


def score_match(claim: Dict[str, Any], transaction: Dict[str, Any]) -> float:
    """
    Score similarity between a claim and a transaction.
    Higher score = better match.
    """

    score = 0.0

    # 1. Amount similarity (strong signal)
    claim_amount = float(claim.get("amount", 0))
    txn_amount = float(transaction.get("amount", 0))

    if claim_amount == txn_amount:
        score += 50
    else:
        diff = abs(claim_amount - txn_amount)
        score += max(0, 50 - diff)  # penalize based on difference

    # 2. Date proximity
    try:
        claim_date = datetime.fromisoformat(claim["date"])
        txn_date = datetime.fromisoformat(transaction["date"])
        days_diff = abs((claim_date - txn_date).days)

        if days_diff == 0:
            score += 30
        elif days_diff <= 2:
            score += 20
        elif days_diff <= 5:
            score += 10
    except:
        pass

    # 3. Merchant similarity (simple string match for now)
    claim_merchant = claim.get("merchant", "").lower()
    txn_merchant = transaction.get("merchant", "").lower()

    if claim_merchant and claim_merchant in txn_merchant:
        score += 20

    return score


def find_best_match(claim: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Given a claim, find the best matching transaction.
    """

    card_number = claim.get("card_number")
    if not card_number:
        return None

    # Pull all transactions for this card
    transactions = filter_transactions(card_number=card_number)

    if not transactions:
        return None

    # Score each transaction
    scored = []
    for txn in transactions:
        s = score_match(claim, txn)
        scored.append((s, txn))

    # Pick the highest score
    scored.sort(key=lambda x: x[0], reverse=True)
    best_score, best_txn = scored[0]

    # Optional threshold: ignore very low scores
    if best_score < 20:
        return None

    return {
        "match_score": best_score,
        "transaction": best_txn
    }