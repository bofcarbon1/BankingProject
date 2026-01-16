from models.data.bank import BankLog
from models.request.BankLog import BankLog
from pathlib import Path
import os

base_dir = Path(__file__).resolve().parent
root_dir = os.path.abspath(os.curdir)
log_file = "app.log"


class BankLogRepository:
    async def log_reader(n=15):
        log_lines = []
        with open(f"{root_dir}/{log_file}", "r") as file:
            for line in file.readlines():
                log_lines.append(BankLog(msg=line, type='INFO'))
                print(f"log_lines: {log_lines}")
        return log_lines
