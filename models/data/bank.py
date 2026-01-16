from odmantic import Model
from bson import datetime


class BankAccount(Model):
    acct_no: str
    routing_no: str
    user: str
    first_name: str
    last_name: str
    password: str

    model_config = {
       "collection": "account"
    }


class AccountBalance(Model):
    acct_no: str
    acct_bal: str

    model_config = {
       "collection": "account-balance"
    }


class AccountTransaction(Model):
    acct_no: str
    amount: str
    date: str
    description: str
    type: str

    model_config = {
       "collection": "account-transaction"
    }


class DbSession(Model):
    session_key: str
    session_name: str
    token: str
    expiry_date: datetime.datetime


class BankLog(Model):
    msg: str
    type: str
