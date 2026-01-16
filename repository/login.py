from models.data.bank import BankAccount

class LoginRepository:

  def __init__(self, engine):
    self.engine = engine

  async def get_account_by_user(self, user: str):
      acct = await self.engine.find_one(BankAccount, BankAccount.user == user)
      return acct
