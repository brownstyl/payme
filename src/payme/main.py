from fastapi import FastAPI, HTTPException
from .services import get_account_balance

app = FastAPI()

balances = {
    "ACC001": 20000,
    "ACC002": 50000,
    "ACC003": 50000,
}

@app.get("/account/{account_id}/balance")

def read_balance(account_id: str):
    available_balance = get_account_balance(account_id, balances)

    if available_balance is None:
        raise HTTPException(status_code=404, detail="Account Not Found!!")

    return {
        "account_id": account_id,
        "balance_kobo": available_balance, 
        "currency": "NGN"
    }