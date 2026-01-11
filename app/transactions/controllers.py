from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.views.database import get_db
from app.transactions.services import deposit, withdraw

router = APIRouter(prefix="/transactions", tags=["Transactions"])

@router.post("/deposit")
async def make_deposit(amount: float, db: AsyncSession = Depends(get_db)):
    try:
        return await deposit(db, account_id=1, amount=amount)
    except ValueError as e:
        raise HTTPException(400, str(e))
