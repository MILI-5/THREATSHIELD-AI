from pydantic import BaseModel

class PromptRequest(BaseModel):
    prompt: str


class ScanResponse(BaseModel):
    risk_score: int
    classification: str
    reason: str
    action: str