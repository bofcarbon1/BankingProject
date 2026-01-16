from pydantic import BaseModel, validator


class BankLoginReq(BaseModel):
    user: str
    password: str
