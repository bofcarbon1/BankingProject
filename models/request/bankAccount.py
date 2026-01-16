from pydantic import BaseModel


class BankAccountReq(BaseModel):
    acct_no: str
    routing_no: str
    user: str
    first_name: str
    last_name: str
    password: str
    