from pydantic import BaseModel

class TransferRequest(BaseModel):
    recipient_account_id: str
    amount_kobo: int