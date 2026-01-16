from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from odmantic import AIOEngine
from motor.motor_asyncio import AsyncIOMotorClient


class SessionDbMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, sess_key: str, sess_name:str, expiry:str):
        super().__init__(app)
        self.sess_key = sess_key
        self.sess_name = sess_name
        self.expiry = expiry
        self.client_od = AsyncIOMotorClient(f"mongodb://localhost:27017/")
        self.engine = AIOEngine(client=self.client_od, database="bank")

    async def dispatch(self, request: Request, call_next):
        try:
            response = await call_next(request)
            return response
        except Exception as e:
            print(e)
            return JSONResponse(content='some problem occurred', status_code=500)