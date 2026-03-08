from app.services.core_api_mock import list_transactions
from app.services.matching import find_best_match

def get_transactions_tool(card_number: str, start_date: str, end_date: str):
    return list_transactions(card_number, start_date, end_date)

def match_transaction_tool():
    def _match(claim: dict):
        return find_best_match(claim)
    return _match