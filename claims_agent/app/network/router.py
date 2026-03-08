def detect_network(card_number: str) -> str:
    if card_number.startswith("4"):
        return "VISA"
    if card_number[0] in ("5", "2"):
        return "MASTERCARD"
    return "UNKNOWN"
