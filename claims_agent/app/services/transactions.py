import json
from pathlib import Path
from datetime import datetime
from typing import List, Optional, Dict, Any


DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "transactions.json"


def load_transactions() -> List[Dict[str, Any]]:
    """Load all transactions from the JSON file."""
    with open(DATA_PATH, "r") as f:
        return json.load(f)


def filter_transactions(
    card_number: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Filter transactions by card number and optional date range."""
    transactions = load_transactions()

    # Filter by card number
    if card_number:
        transactions = [
            t for t in transactions if t["card_number"] == card_number
        ]

    # Filter by date range
    if start_date:
        start = datetime.fromisoformat(start_date)
        transactions = [
            t for t in transactions
            if datetime.fromisoformat(t["date"]) >= start
        ]

    if end_date:
        end = datetime.fromisoformat(end_date)
        transactions = [
            t for t in transactions
            if datetime.fromisoformat(t["date"]) <= end
        ]

    return transactions