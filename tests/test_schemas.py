import pytest
from pydantic import ValidationError
from payme.schemas import TransferRequest

def test_transfer_request_accepts_positive_amount():
    #ARRANGE
    recipient_user_id = "ACC001"
    amount_kobo = 500000

    #ACT
    request = TransferRequest(
       recipient_account_id= recipient_user_id,
       amount_kobo= amount_kobo)

    #ASSERT
    assert request.amount_kobo == 500000