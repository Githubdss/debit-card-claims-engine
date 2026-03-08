from app.services.fraud_api_mock import get_fraud_score

def fraud_score_tool(transaction):
    return get_fraud_score(transaction)
