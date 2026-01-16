from typing import Dict, Any
from models.data.bank import BankAccount, AccountBalance, AccountTransaction


class BankAccountRepository:

  def __init__(self, engine):
    self.engine = engine

  async def get_all_accounts(self):
    accts = await self.engine.find(BankAccount)
    return accts

  async def get_account_by_account_no(self, accountno: str):
    acct = await self.engine.find_one(BankAccount, BankAccount.acct_no == accountno)
    return acct

  async def get_balance_by_account_no(self, accountno: str):
    balance = await self.engine.find_one(AccountBalance, AccountBalance.acct_no == accountno)
    return balance

  async def get_transactions_by_account_no(self, accountno: str):
    transactions = await self.engine.find(AccountTransaction, AccountTransaction.acct_no == accountno)
    return transactions
