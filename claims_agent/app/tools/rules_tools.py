from app.services.rules_engine import evaluate_claim_rules

def rules_tool(claim, transaction):
    return evaluate_claim_rules(claim, transaction)
