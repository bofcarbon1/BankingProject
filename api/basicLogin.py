
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBasicCredentials

from models.request.bankLogin import BankLoginReq
from services.security1 import authenticate, http_basic
from util.custom_routes import CustomRoute

from db_config.odmantic_config import create_db_engine
from fastapi.templating import Jinja2Templates
#from repository.bankAccount import BankAccountRepository
from repository.login import LoginRepository

from uvicorn.config import logging

logging.basicConfig(filename="app.log",
                    format='%(asctime)s %(message)s',
                    filemode='w')
logger=logging.getLogger()
logger.setLevel(level='FATAL')


templates = Jinja2Templates(directory="templates")

router = APIRouter()
router.route_class = CustomRoute

# We take a request of a user and password from a login page
# Probably we also get a key
# We set some isAuthenticated boolean value
# We call the security service passing the credentials
# We get a positive we set is Authenticated to true
# Back on the Angular ionic web app we redirect to bank home page with balance


@router.get("/login")
async def login(credentials: HTTPBasicCredentials = Depends(http_basic), engine=Depends(create_db_engine)):
    print("starting login repository process...")
    repo: LoginRepository = LoginRepository(engine)
    print("credentials.username: ", credentials.username)
    account = await repo.get_account_by_user(credentials.username)
    # if authenticate(credentials, account) and not account == None:
    print(account)
    return account
    # else:
    #    raise HTTPException(
    #        status_code=400, detail="Incorrect username or password")

