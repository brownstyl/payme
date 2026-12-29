from fastapi.testclient import TestClient
from payme.main import app

def test_read_existing_account_balance():
    client = TestClient(app)
    response = client.get("/account/ACC001/balance")
    response.status_code
    assert response['account_balance'] == 20000