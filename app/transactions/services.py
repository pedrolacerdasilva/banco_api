from sqlalchemy.ext.asyncio import AsyncSession
from app.transactions.models import Transaction

async def deposit(db: AsyncSession, account, amount: float):
    if amount <= 0:
        raise ValueError("Valor inválido")

    account.balance += amount
    transaction = Transaction(type="deposit", amount=amount, account=account)

    db.add(transaction)
    await db.commit()
    return transaction


async def withdraw(db: AsyncSession, account, amount: float):
    if amount <= 0:
        raise ValueError("Valor inválido")

    if account.balance < amount:
        raise ValueError("Saldo insuficiente")

    account.balance -= amount
    transaction = Transaction(type="withdraw", amount=amount, account=account)

    db.add(transaction)
    await db.commit()
    return transaction
