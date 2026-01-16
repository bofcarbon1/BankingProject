from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from fastapi.templating import Jinja2Templates
from models.request.bankAccount import BankAccountReq

from db_config.odmantic_config import create_db_engine
from repository.bankAccount import BankAccountRepository
from util.custom_routes import CustomRoute

from json import dumps, loads

templates = Jinja2Templates(directory="templates")

router = APIRouter()
router.route_class = CustomRoute


@router.get("/bankaccount/list/all")
async def list_acct(request: Request, engine=Depends(create_db_engine)):
    repo: BankAccountRepository = BankAccountRepository(engine)
    result = await repo.get_all_accounts()
    return result


@router.get("/bankaccount/byaccountno/{accountno}")
async def account_by_accountno(accountno: str, engine=Depends(create_db_engine)):
    print("starting bank account by account repository process...")
    repo: BankAccountRepository = BankAccountRepository(engine)
    result = await repo.get_account_by_account_no(accountno)
    print(result)
    return result


@router.get("/accountbalance/byaccountno/{accountno}")
async def balance_by_accountno(accountno: str, engine=Depends(create_db_engine)):
    print("starting balance by account repository process...")
    repo: BankAccountRepository = BankAccountRepository(engine)
    result = await repo.get_balance_by_account_no(accountno)
    print(result)
    return result


@router.get("/accounttransactions/byaccountno/{accountno}")
async def transactions_by_accountno(accountno: str, engine=Depends(create_db_engine)):
    print("starting balance by account repository process...")
    repo: BankAccountRepository = BankAccountRepository(engine)
    result = await repo.get_transactions_by_account_no(accountno)
    print(result)
    return result
