from pydantic import BaseModel, validator


class BankLog(BaseModel):
    msg: str
    type: str
