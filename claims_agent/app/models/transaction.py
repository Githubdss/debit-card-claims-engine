from pydantic import BaseModel

class Transaction(BaseModel):
    transaction_id: str
    date: str
    amount: float
    merchant: str
    mcc: str
    network: str
    status: str
