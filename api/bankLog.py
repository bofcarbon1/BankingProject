from fastapi import APIRouter, Request
from repository.bankLog import BankLogRepository

router = APIRouter()


@router.get("/log/list")
async def list_bank_log(request: Request):
    repo: BankLogRepository = BankLogRepository()
    result = await repo.log_reader()
    return result
