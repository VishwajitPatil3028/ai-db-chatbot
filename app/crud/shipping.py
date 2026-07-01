from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.shipping import Shipping
from app.schemas.shipping import (
    ShippingCreate,
    ShippingUpdate,
)


class ShippingCRUD:

    async def create(self, db: AsyncSession, shipping: ShippingCreate):

        db_shipping = Shipping(**shipping.model_dump())

        db.add(db_shipping)

        await db.commit()

        await db.refresh(db_shipping)

        return db_shipping

    async def get_all(self, db: AsyncSession):

        result = await db.execute(select(Shipping))

        return result.scalars().all()

    async def get(self, db: AsyncSession, shipping_id: int):

        result = await db.execute(
            select(Shipping).where(
                Shipping.id == shipping_id
            )
        )

        return result.scalar_one_or_none()

    async def update(
        self,
        db: AsyncSession,
        shipping_id: int,
        shipping: ShippingUpdate,
    ):

        db_shipping = await self.get(
            db,
            shipping_id,
        )

        if db_shipping is None:
            return None

        update_data = shipping.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(db_shipping, key, value)

        await db.commit()

        await db.refresh(db_shipping)

        return db_shipping

    async def delete(
        self,
        db: AsyncSession,
        shipping_id: int,
    ):

        db_shipping = await self.get(
            db,
            shipping_id,
        )

        if db_shipping is None:
            return None

        await db.delete(db_shipping)

        await db.commit()

        return db_shipping


shipping_crud = ShippingCRUD()