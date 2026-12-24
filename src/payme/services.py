#get user account balance
def get_account_balance(account_id: str, balances: dict[str, int]) -> int | None:
   return balances.get(account_id)


balances = {
    "ACC001": 20000,
    "ACC002": 50000,
}

print(get_account_balance("ACC001", balances))