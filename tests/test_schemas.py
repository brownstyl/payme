from payme.schemas import TransferRequest


def test_transfer_request_accepts_positive_amount():
    request = TransferRequest(
        recipient_account_id="ACC001",
        amount_kobo=500_000,
    )

    assert request.amount_kobo == 500_000
