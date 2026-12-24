#get user account balance
def get_account_balance(account_id: str, balances: dict[str, int]) -> int | None:
   return balances.get(account_id)