from fastapi.testclient import TestClient
from payme.main import app

#Using (AAA) Arrange, Act and Assert
def test_read_existing_account_balance():
    #ARRANGE
    client = TestClient(app)

    #ACT
    response = client.get("/account/ACC001/balance")

    #ASSERT
    assert response.status_code == 200

    data = response.json()


    assert data['balance_kobo'] == 20000
    assert data['account_id'] == "ACC001"
    assert data['currency'] == "NGN"


def test_read_missing_account_balance():
    #ARRANGE
    client = TestClient(app)

    #ACT
    response = client.get("/account/ACC099/balance")

    #ASSERT
    assert response.status_code == 404

    data = response.json()
    assert  data['detail'] == "Account Not Found!!"
