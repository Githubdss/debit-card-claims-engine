from datetime import datetime

MOCK_TRANSACTIONS = [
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
    },
    {
        "card_number": "512345******5678",
        "transaction_id": "TX2001",
        "date": "2025-01-20",
        "amount": 75.25,
        "merchant": "ELECTRO WORLD",
        "mcc": "5732",
        "network": "MASTERCARD",
        "status": "POSTED"
    }
]

def list_transactions(card_number: str, start_date: str, end_date: str):
    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")

    results = []
    for tx in MOCK_TRANSACTIONS:
        if tx["card_number"] != card_number:
            continue

        tx_date = datetime.strptime(tx["date"], "%Y-%m-%d")
        if start <= tx_date <= end:
            results.append(tx)

    return results