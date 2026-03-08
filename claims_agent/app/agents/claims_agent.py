from app.tools.transaction_tools import get_transactions_tool
from app.tools.rules_tools import rules_tool
from app.tools.fraud_tools import fraud_score_tool
from app.network.router import detect_network
from app.services.audit_log import log_event
from difflib import SequenceMatcher
from datetime import datetime, timedelta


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
        best_match = None
        best_score = 0

        dispute_date = datetime.strptime(claim.dispute_date, "%Y-%m-%d")

        for tx in transactions:
            score = 0

            # 1. Amount match (strongest signal)
            if abs(tx["amount"] - claim.dispute_amount) < 0.01:
                score += 50

            # 2. Date proximity (±1 day)
            tx_date = datetime.strptime(tx["date"], "%Y-%m-%d")
            if abs((tx_date - dispute_date).days) <= 1:
                score += 30

            # 3. Merchant similarity
            merchant_similarity = SequenceMatcher(None, tx["merchant"], claim.merchant or "").ratio()
            score += int(merchant_similarity * 20)

            # 4. Status filter
            if tx["status"] not in ("POSTED", "SETTLED"):
                continue

            # Track best match
            if score > best_score:
                best_score = score
                best_match = tx

        return best_match

    def _make_decision(self, rules_result, fraud_result):
        if not rules_result["rules_passed"]:
            return {"provisional_credit": False, "reason": "Rules failed"}

        if fraud_result["risk"] == "HIGH":
            return {"provisional_credit": False, "reason": "High fraud risk"}

        return {"provisional_credit": True, "reason": "Low risk"}
