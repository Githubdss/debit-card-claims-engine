from pydantic import BaseModel

class Evidence(BaseModel):
    evidence_id: str
    claim_id: str
    description: str
    file_path: str
