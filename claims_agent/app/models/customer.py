from pydantic import BaseModel

class Customer(BaseModel):
    customer_id: str
    name: str
    card_number: str
