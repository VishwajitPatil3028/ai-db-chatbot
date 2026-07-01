from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.order import Order
from app.models.product import Product
from app.models.order_item import OrderItem


class OrderService:

    async def calculate_order_total(
        self,
        db: AsyncSession,
        order_id: int,
    ):

        result = await db.execute(
            select(OrderItem).where(OrderItem.order_id == order_id)
        )

        items = result.scalars().all()

        total = sum(item.quantity * item.unit_price for item in items)

        order = await db.get(Order, order_id)

        order.total_amount = total

        await db.commit()

        return order

    async def reduce_stock(
        self,
        db: AsyncSession,
        product_id: int,
        quantity: int,
    ):

        product = await db.get(Product, product_id)

        if product.stock < quantity:
            raise Exception("Insufficient stock")

        product.stock -= quantity

        await db.commit()

    async def restore_stock(
        self,
        db: AsyncSession,
        product_id: int,
        quantity: int,
    ):

        product = await db.get(Product, product_id)

        product.stock += quantity

        await db.commit()


order_service = OrderService()
