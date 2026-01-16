from fastapi import FastAPI;
from starlette.templating import Jinja2Templates


# At the main app level we will have references to APIs
# Building backwards we will get here later

from api import bankAccount, bankLog, basicLogin

from db_config.odmantic_config import create_db_connection, close_db_connection
from fastapi.middleware.cors import CORSMiddleware

from starlette.middleware.sessions import SessionMiddleware
from fastapi.middleware import Middleware

# from repository import digestLogin
from util.auth_session import SessionDbMiddleware
from fastapi.openapi.utils import get_openapi
from uvicorn.config import logging  # logger

from pathlib import Path

base_dir = Path(__file__).resolve().parent

# Log configuration
log_file = "app.log"
logging.basicConfig(filename="app.log",
                    format='%(asctime)s %(message)s',
                    filemode='w')
logger=logging.getLogger()
logger.setLevel(level='FATAL')


def update_api_schema():
   DOC_TITLE = "Bank API"
   DOC_VERSION = "1.0"
   openapi_schema = get_openapi(
       title=DOC_TITLE,
       version=DOC_VERSION,
       routes=app.routes,
   )
   openapi_schema["info"] = {
       "title" : DOC_TITLE,
       "version" : DOC_VERSION,
       "description" : "This application is a prototype.",
       "contact": {
           "name": "Brian Quinn",
           "url": "https://ph.linkedin.com/in/sjct",
           "email": "bofcarbon1@gmail.com"
       },
       "license": {
           "name": "Apache 2.0",
           "url": "https://www.apache.org/licenses/LICENSE-2.0.html"
       },
   }

   app.openapi_schema = openapi_schema
   return openapi_schema


origins = [
    "*",
    "https://localhost",
    "http://localhost",
    "http://localhost:3000",
    "ttps://localhost:8080",
    "http://localhost:8080",
    "http://localhost:8100",
    "http://127.0.0.1:8088",
]


app = FastAPI(middleware=[
    Middleware(SessionMiddleware, secret_key='7UzGQS7woBazLUtVQJG39ywOP7J7lkPkB0UmDhMgBR8=',
              session_cookie="session_vars"),
    Middleware(SessionDbMiddleware, sess_key='7UzGQS7woBazLUtVQJG39ywOP7J7lkPkB0UmDhMgBR8=',
               sess_name='session_db', expiry='2020-10-10')
    ],
    title="Related Blog Articles",
    description="This API was built with FastAPI and exists to process stats.",
    version="1.0.0",
    servers=[
      {
        "url": "http://localhost:8000",
        "description": "Development Server"
      },
      {
        "url": "https://localhost:8002",
        "description": "Testing Server",
      }
    ]
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["POST", "GET", "DELETE", "PATCH", "PUT"],
    allow_headers=["Access-Control-Allow-Origin",
                   "Access-Control-Allow-Credentials",
                   "Access-Control-Allow-Headers",
                   "Access-Control-Max-Age"],
    max_age=3600
    )

app.include_router(bankAccount.router, prefix="/api")
app.include_router(bankLog.router, prefix="/api")
app.include_router(basicLogin.router, prefix="/api")

templates = Jinja2Templates(directory=str(Path(base_dir, "templates")))


@app.on_event("startup")
async def initialize():
    create_db_connection()
    # Override the openapi() default schema
    update_api_schema()


@app.on_event("shutdown")
async def destroy():
    close_db_connection()
