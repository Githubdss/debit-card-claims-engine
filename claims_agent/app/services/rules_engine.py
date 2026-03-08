from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from config.holidays import is_holiday

def _parse_date(date_str: str) -> datetime:
    return datetime.strptime(date_str, "%Y-%m-%d")


def _rule_60_day_window(claim, transaction) -> Dict[str, Any]:
    tx_date = _parse_date(transaction["date"])
    dispute_date = _parse_date(claim.dispute_date)
    days_diff = (dispute_date - tx_date).days

    passed = days_diff <= 60
    return {
        "rule": "60_DAY_WINDOW",
        "passed": passed,
        "details": {"days_diff": days_diff},
    }


def _rule_amount_match(claim, transaction) -> Dict[str, Any]:
    diff = abs(transaction["amount"] - claim.dispute_amount)
    passed = diff < 0.01
    return {
        "rule": "AMOUNT_MATCH",
        "passed": passed,
        "details": {"difference": diff},
    }


def _rule_status_eligible(transaction) -> Dict[str, Any]:
    passed = transaction["status"] in ("POSTED", "SETTLED")
    return {
        "rule": "STATUS_ELIGIBLE",
        "passed": passed,
        "details": {"status": transaction["status"]},
    }


def _rule_mcc_basic_screen(transaction) -> Dict[str, Any]:
    # Simple example: treat gambling MCCs as ineligible
    high_risk_mcc = {"7995"}  # Gambling
    passed = transaction["mcc"] not in high_risk_mcc
    return {
        "rule": "MCC_BASIC_SCREEN",
        "passed": passed,
        "details": {"mcc": transaction["mcc"]},
    }


def evaluate_claim_rules(claim, transaction) -> Dict[str, Any]:
    """
    Day 11: Reg E-style rules evaluation.
    Returns overall pass/fail + individual rule results.
    """
    rules: List[Dict[str, Any]] = []

    rules.append(_rule_60_day_window(claim, transaction))
    rules.append(_rule_amount_match(claim, transaction))
    rules.append(_rule_status_eligible(transaction))
    rules.append(_rule_mcc_basic_screen(transaction))

    rules_passed = all(r["passed"] for r in rules)
    failed_rules = [r for r in rules if not r["passed"]]

    return {
        "rules_passed": rules_passed,
        "rules": rules,
        "failed_rules": failed_rules,
    }

def is_unauthorized(claim: Dict[str, Any], transaction: Dict[str, Any]) -> bool:
    """
    Determine if a transaction is unauthorized under Reg E.
    """
    # If the consumer says they did not perform the transaction
    if claim.get("dispute_reason") == "unauthorized":
        return True

    # If the merchant does not match expected merchant
    if claim.get("merchant") and claim["merchant"].lower() not in transaction["merchant"].lower():
        return True

    # If the channel is suspicious (e.g., ecommerce but consumer claims no online activity)
    if claim.get("channel") == "pos" and transaction["channel"] == "ecommerce":
        return True

    return False

def add_business_days(start_date: datetime, business_days: int) -> datetime:
    """Add business days, skipping weekends and configured holidays."""
    current = start_date
    added = 0

    while added < business_days:
        current += timedelta(days=1)
        # Skip weekends
        if current.weekday() >= 5:
            continue
        # Skip holidays
        if is_holiday(current.date()):
            continue
        added += 1
    return current

def calculate_provisional_credit_deadline(claim_date: str) -> str:
    """
    Reg E requires provisional credit within 10 business days.
    """
    date = datetime.fromisoformat(claim_date)
    deadline = add_business_days(date, 10)
    return deadline.date().isoformat()

def calculate_final_resolution_deadline(claim_date: str) -> str:
    """
    Reg E requires final resolution within 45 days.
    """
    date = datetime.fromisoformat(claim_date)
    deadline = date + timedelta(days=45)
    return deadline.date().isoformat()


def apply_reg_e_rules(claim: Dict[str, Any], matched: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Apply Reg E rules to determine liability, provisional credit, and deadlines.
    """

    if not matched:
        return {
            "reg_e_status": "no_match_found",
            "consumer_liability": 0,
            "provisional_credit_required": True,
            "provisional_credit_deadline": calculate_provisional_credit_deadline(claim["date"]),
            "final_resolution_deadline": calculate_final_resolution_deadline(claim["date"])
        }

    transaction = matched["transaction"]
    unauthorized = is_unauthorized(claim, transaction)

    if unauthorized:
        return {
            "reg_e_status": "unauthorized",
            "consumer_liability": 0,
            "provisional_credit_required": True,
            "provisional_credit_deadline": calculate_provisional_credit_deadline(claim["date"]),
            "final_resolution_deadline": calculate_final_resolution_deadline(claim["date"]),
            "matched_transaction": transaction,
            "match_score": matched["match_score"]
        }

    # Authorized transaction → consumer liable
    return {
        "reg_e_status": "authorized",
        "consumer_liability": transaction["amount"],
        "provisional_credit_required": False,
        "matched_transaction": transaction,
        "match_score": matched["match_score"]
    }