from pydantic import BaseModel, Field

class TransferRequest(BaseModel):
    recipient_account_id: str
    amount_kobo: int = Field(gt=0)