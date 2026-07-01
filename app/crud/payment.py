from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.payment import Payment
from app.schemas.payment import (
    PaymentCreate,
    PaymentUpdate,
)


class PaymentCRUD:
    async def create(
        self,
        db: AsyncSession,
        payment: PaymentCreate,
    ):
        db_payment = Payment(**payment.model_dump())

        db.add(db_payment)

        await db.commit()

        await db.refresh(db_payment)

        return db_payment

    async def get(
        self,
        db: AsyncSession,
        payment_id: int,
    ):
        result = await db.execute(
            select(Payment).where(
                Payment.id == payment_id,
            )
        )
        return result.scalar_one_or_none()

    async def update(
        self,
        db: AsyncSession,
        payment_id: int,
        payment: PaymentUpdate,
    ):
        db_payment = await self.get(
            db,
            payment_id,
        )

        if db_payment is None:
            return None

        update_data = payment.model_dump(
            exclude_unset=True,
        )

        for key, value in update_data.items():
            setattr(db_payment, key, value)

        await db.commit()

        await db.refresh(db_payment)

        return db_payment

    async def delete(
        self,
        db: AsyncSession,
        payment_id: int,
    ):

        db_payment = await self.get(
            db,
            payment_id,
        )

        if db_payment is None:
            return None

        await db.delete(db_payment)

        await db.commit()

        return db_payment


payment_crud = PaymentCRUD()
