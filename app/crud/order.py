from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.order import Order
from app.schemas.order import (
    OrderCreate,
    OrderUpdate,
)


class OrderCRUD:

    async def create(
        self,
        db: AsyncSession,
        order: OrderCreate,
    ):

        db_order = Order(**order.model_dump())

        db.add(db_order)

        await db.commit()

        await db.refresh(db_order)

        return await self.get(db, db_order.id)

    async def get_all(
        self,
        db: AsyncSession,
    ):

        result = await db.execute(
            select(Order).options(
                selectinload(Order.customer),
                selectinload(Order.order_items),
            )
        )

        return result.scalars().all()

    async def get(
        self,
        db: AsyncSession,
        order_id: int,
    ):

        result = await db.execute(
            select(Order)
            .options(
                selectinload(Order.customer),
                selectinload(Order.order_items),
            )
            .where(Order.id == order_id)
        )

        return result.scalar_one_or_none()

    async def update(
        self,
        db: AsyncSession,
        order_id: int,
        order: OrderUpdate,
    ):

        db_order = await self.get(
            db,
            order_id,
        )

        if db_order is None:
            return None

        update_data = order.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_order, key, value)

        await db.commit()

        await db.refresh(db_order)

        return await self.get(
            db,
            order_id,
        )

    async def delete(
        self,
        db: AsyncSession,
        order_id: int,
    ):

        db_order = await self.get(
            db,
            order_id,
        )

        if db_order is None:
            return None

        await db.delete(db_order)

        await db.commit()

        return db_order


order_crud = OrderCRUD()
