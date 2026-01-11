print(">>> MAIN CORRETO CARREGADO <<<")

from fastapi import FastAPI
from app.transactions.controllers import router as transactions_router

app = FastAPI(title="API Bancária Assíncrona")

app.include_router(transactions_router)
