import pytest
from pydantic import ValidationError

from payme.schemas import TransferRequest


def test_transfer_request_accepts_positive_amount():
    request = TransferRequest(
        recipient_account_id="ACC001",
        amount_kobo=500_000,
    )

    assert request.amount_kobo == 500_000


@pytest.mark.parametrize("amount_kobo", [0, -1])
def test_transfer_request_rejects_nonpositive_amount(amount_kobo):
    with pytest.raises(ValidationError):
        TransferRequest(
            recipient_account_id="ACC001",
            amount_kobo=amount_kobo,
        )
