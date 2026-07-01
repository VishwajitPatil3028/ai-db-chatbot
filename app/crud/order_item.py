from sqlalchemy import select
from app.services.order_service import order_service
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.order_item import OrderItem

from app.schemas.order_item import (
    OrderItemCreate,
    OrderItemUpdate,
)


class OrderItemCRUD:

    async def create(
        self,
        db: AsyncSession,
        order_item: OrderItemCreate,
    ):

        await order_service.reduce_stock(
            db,
            order_item.product_id,
            order_item.quantity,
        )

        db_item = OrderItem(**order_item.model_dump())

        db.add(db_item)

        await db.commit()

        await db.refresh(db_item)

        await order_service.calculate_order_total(
            db,
            order_item.order_id,
        )

        return await self.get(
            db,
            db_item.id,
        )

    async def get_all(
        self,
        db: AsyncSession,
    ):

        result = await db.execute(
            select(OrderItem).options(
                selectinload(OrderItem.product),
                selectinload(OrderItem.order),
            )
        )

        return result.scalars().all()

    async def get(
        self,
        db: AsyncSession,
        item_id: int,
    ):

        result = await db.execute(
            select(OrderItem)
            .options(
                selectinload(OrderItem.product),
                selectinload(OrderItem.order),
            )
            .where(OrderItem.id == item_id)
        )

        return result.scalar_one_or_none()

    async def update(
        self,
        db: AsyncSession,
        item_id: int,
        order_item: OrderItemUpdate,
    ):

        db_item = await self.get(
            db,
            item_id,
        )

        if db_item is None:
            return None

        old_quantity = db_item.quantity

        update_data = order_item.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_item, key, value)

        quantity_difference = db_item.quantity - old_quantity

        if quantity_difference > 0:

            await order_service.reduce_stock(
                db,
                db_item.product_id,
                quantity_difference,
            )

        elif quantity_difference < 0:

            await order_service.restore_stock(
                db,
                db_item.product_id,
                abs(quantity_difference),
            )

        await db.commit()

        await db.refresh(db_item)

        await order_service.calculate_order_total(
            db,
            db_item.order_id,
        )

        return await self.get(
            db,
            item_id,
        )

    async def delete(
        self,
        db: AsyncSession,
        item_id: int,
    ):

        db_item = await self.get(
            db,
            item_id,
        )

        if db_item is None:
            return None

        await order_service.restore_stock(
            db,
            db_item.product_id,
            db_item.quantity,
        )

        order_id = db_item.order_id

        await db.delete(db_item)

        await db.commit()

        await order_service.calculate_order_total(
            db,
            order_id,
        )

        return db_item


order_item_crud = OrderItemCRUD()
