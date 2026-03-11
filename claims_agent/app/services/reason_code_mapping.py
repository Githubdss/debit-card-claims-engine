# Mastercard reason code → required evidence mapping
MASTERCARD_REASON_CODE_MAP = {
    "4855": [
        "Proof of non-delivery",
        "Merchant communication attempts"
    ],
    "4834": [
        "Proof of services not provided",
        "Merchant communication attempts"
    ],
    # Add more as needed
}

# Visa reason code → required evidence mapping
VISA_REASON_CODE_MAP = {
    "10.4": [
        "Cardholder statement",
        "Proof of fraud",
        "Transaction receipt"
    ],
    "13.1": [
        "Proof of cancellation",
        "Merchant communication attempts"
    ],
    # Add more as needed
}